"""``ankor check``: verify a project by running its pack's steps (ADR-0044).

The steps (format, analysis, build, tests, coverage…) are declared in the pack's
``pack.yaml``. ``ankor check``:

1. finds the project (the nearest folder, going up, that has an ``.ankor.yaml``);
2. picks the steps to run: only those whose analysis tool is enabled in
   ``.ankor.yaml``, and only the fast ones with ``--fast`` or one with ``--step``;
3. runs them in an order that respects their ``needs``, each inside the
   project's container;
4. marks a step as failed when its command fails, or when its output matches the
   step's ``fail_if_output_matches`` (for tools that report errors but exit with
   code 0, such as LiquidJava);
5. reports steps that depend on a failed step as ``skipped``, without running them.

The exit code is 0 when every step that ran passed and 1 otherwise, so hooks and
CI can rely on it. With ``--json`` the result is a single JSON document with the
status, duration and errors (file, line and message, when they can be read from
the output) of each step.
"""

import logging
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from ankor.errors import AnkorError
from ankor.models.pack import Pack, Step
from ankor.models.project_config import ProjectConfig
from ankor.options import GlobalOptions
from ankor.services import docker
from ankor.services.config_files import load_yaml_model
from ankor.services.logs import configure_logging
from ankor.services.output import Output
from ankor.services.packs import load_pack

logger = logging.getLogger(__name__)

CONFIG_FILE = ".ankor.yaml"
# Error lines Maven tools print, turned into file/line/message (ADR-0044):
#   compiler, Error Prone, NullAway, Checker Framework:
#     [ERROR] /workspace/src/main/java/a/B.java:[5,21] message
#   Checkstyle:
#     [WARN] /workspace/src/main/java/a/B.java:9:20: message [RuleName]
ERROR_PATTERNS = [
    re.compile(r"\[ERROR\] /workspace/(?P<file>[^:\[]+):\[(?P<line>\d+),\d+\] (?P<message>.+)"),
    re.compile(r"\[WARN\] /workspace/(?P<file>[^:\[]+):(?P<line>\d+):\d+: (?P<message>.+)"),
]
PLACEHOLDER = re.compile(r"\{([a-z_.]+)\}")
# Colour codes some tools print even without a terminal (LiquidJava does).
ANSI_COLOUR = re.compile(r"\x1b\[[0-9;]*m")
# LiquidJava prints the message and, a few lines below, where it happened:
#   Refinement Error: found `a == -1` but expected `a > 0`
#   ...
#   /workspace/src/main/java/a/B.java:12
LIQUIDJAVA_MESSAGE = re.compile(r"^(?P<message>(State )?Refinement Error: .+)$")
LIQUIDJAVA_PLACE = re.compile(r"^/workspace/(?P<file>\S+\.java):(?P<line>\d+)$")


@dataclass(frozen=True)
class CheckRequest:
    """What was typed on the command line."""

    fast: bool = False
    step: str | None = None
    start: Path = Path()  # folder from which the project is searched for


def find_project(start: Path) -> Path:
    """Return the nearest folder, from ``start`` upwards, containing ``.ankor.yaml``."""
    folder = start.resolve()
    # `[folder, *folder.parents]` is the folder itself followed by each parent
    # up to the root, e.g. /a/b/c, /a/b, /a, /.
    for candidate in [folder, *folder.parents]:
        if (candidate / CONFIG_FILE).is_file():
            return candidate
    raise AnkorError(
        "This folder is not inside an Ankor project (no .ankor.yaml found).",
        hint="Run the command inside a project created with `ankor new`.",
    )


def select_steps(pack: Pack, config: ProjectConfig, request: CheckRequest) -> list[Step]:
    """The steps to run, in the pack's order, according to the tools and options."""
    enabled = set(config.analysis.tools) if config.analysis else set()
    steps = [step for step in pack.steps if step.tool is None or step.tool in enabled]

    if request.step is not None:
        names = [step.name for step in steps]
        if request.step not in names:
            raise AnkorError(
                f"Unknown or disabled step '{request.step}'.",
                hint=f"Steps of this project: {', '.join(names)}.",
            )
        return [step for step in steps if step.name == request.step]
    if request.fast:
        return [step for step in steps if step.fast]
    return steps


def in_dependency_order(steps: list[Step]) -> list[Step]:
    """Order ``steps`` so that each comes after the steps it needs.

    The pack's order is kept wherever ``needs`` allows it. Dependencies on steps
    that are not being run (for example with ``--fast``) are ignored. ``pack.yaml``
    is validated to have no cycles, so this always terminates.
    """
    by_name = {step.name: step for step in steps}
    ordered: list[Step] = []
    placed: set[str] = set()

    def place(step: Step) -> None:
        if step.name in placed:
            return
        for name in step.needs:
            if name in by_name:  # only dependencies that are part of this run
                place(by_name[name])
        placed.add(step.name)
        ordered.append(step)

    for step in steps:
        place(step)
    return ordered


def fill_placeholders(command: list[str], config: ProjectConfig) -> list[str]:
    """Replace ``{coverage.lines}`` and ``{coverage.branches}`` in a step's command.

    This is how the thresholds in ``.ankor.yaml`` reach the build: the Java pack's
    coverage step passes ``-Dcoverage.lines={coverage.lines}`` to Maven (ADR-0035).
    """
    values = {
        "coverage.lines": str(config.coverage.lines),
        "coverage.branches": str(config.coverage.branches),
    }

    def replace(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in values:
            raise AnkorError(
                f"Unknown placeholder {{{key}}} in a pack command.",
                hint=f"Available placeholders: {', '.join(sorted(values))}.",
            )
        return values[key]

    return [PLACEHOLDER.sub(replace, word) for word in command]


def extract_errors(output: str) -> list[dict[str, Any]]:
    """File, line and message of each error recognised in a step's output."""
    errors: list[dict[str, Any]] = []
    seen: set[tuple[str, int, str]] = set()

    def add(file: str, line: int, message: str) -> None:
        key = (file, line, message.strip())
        if key not in seen:  # Maven often prints the same error twice
            seen.add(key)
            errors.append({"file": key[0], "line": key[1], "message": key[2]})

    pending: str | None = None  # a LiquidJava message waiting for its location
    for line in strip_colours(output).splitlines():
        line = line.strip()
        for pattern in ERROR_PATTERNS:
            match = pattern.search(line)
            if match:
                add(match["file"], int(match["line"]), match["message"])
                break
        if message := LIQUIDJAVA_MESSAGE.match(line):
            pending = message["message"]
        elif pending and (place := LIQUIDJAVA_PLACE.match(line)):
            add(place["file"], int(place["line"]), pending)
            pending = None  # later locations ("declared here") belong to the same error
    return errors


def strip_colours(text: str) -> str:
    """Remove terminal colour codes such as ``\\x1b[1;31m``."""
    return ANSI_COLOUR.sub("", text)


def step_failed(step: Step, returncode: int, output: str) -> bool:
    """Whether a step failed: a non-zero exit code, or output matching its pattern."""
    if returncode != 0:
        return True
    return bool(step.fail_if_output_matches and re.search(step.fail_if_output_matches, output))


# Lines Maven adds to every failure that never explain it, plus its progress lines.
MAVEN_NOISE = re.compile(
    r"^\[INFO\]|^\[ERROR\]\s*$|To see the full stack trace|Re-run Maven using|"
    r"For more information about the errors|\[Help \d+\]|^\[ERROR\] -> "
)


def summary(text: str, count: int = 5) -> str:
    """The last ``count`` meaningful lines of a failed step's output.

    Tools print their conclusion near the end ("Rule violated for bundle…",
    "Coverage checks have not been met"), followed by generic Maven help lines,
    which are left out.
    """
    lines = [line.strip() for line in text.splitlines()]
    useful = [line for line in lines if line and not MAVEN_NOISE.search(line)]
    return "\n".join(useful[-count:])


def run(options: GlobalOptions, request: CheckRequest, output: Output | None = None) -> int:
    """Run the checks of the project around ``request.start``; return the exit code."""
    output = output or Output(options)
    try:
        project = find_project(request.start)
        log_file = configure_logging(options, log_dir=project / ".ankor" / "logs", command="check")
        config = load_yaml_model(project / CONFIG_FILE, ProjectConfig)
        pack = load_pack(config.pack).pack
        steps = in_dependency_order(select_steps(pack, config, request))
    except AnkorError as error:
        output.error(error)
        output.finish(ok=False)
        return 1

    failed: set[str] = set()  # names of steps that failed or were skipped
    try:
        for step in steps:
            blocking = [name for name in step.needs if name in failed]
            if blocking:
                failed.add(step.name)
                output.step(step.name, "skipped", details=f"needs {', '.join(blocking)}")
                continue

            command = fill_placeholders(step.command, config)
            logger.info("step %s: %s", step.name, " ".join(command))
            result = docker.compose_run(project, command)
            text = strip_colours(result.stdout + result.stderr)
            if step_failed(step, result.returncode, text):
                failed.add(step.name)
                errors = extract_errors(text)
                output.step(
                    step.name,
                    "failed",
                    duration=result.duration,
                    details="" if errors else summary(text),
                    errors=errors,
                )
            else:
                output.step(step.name, "ok", duration=result.duration)
    except AnkorError as error:  # Docker missing or not running
        output.error(error)
        output.finish(ok=False, result={"project": str(project)})
        return 1

    ok = not failed
    if not ok and log_file is not None:
        output.info(f"Full output of every step: {log_file}")
    output.finish(ok=ok, result={"project": str(project), "log": str(log_file)})
    return 0 if ok else 1
