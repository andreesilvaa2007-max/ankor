"""``ankor task``: let a coding agent do a task, verify it and keep the result.

The flow (ADR-0054, ADR-0055, ADR-0057, ADR-0060, ADR-0068, ADR-0080, ADR-0081):

1. **Refuse nested tasks**: inside an agent's container ``ANKOR_TASK_DEPTH`` is 1,
   so an agent cannot start another task (ADR-0022).
2. **Prepare**: the working tree must be clean; a branch ``agent/<id>`` is created
   (or ``--branch`` is used); the agent's settings are written; the request is
   rendered from ``.ankor/prompts/task.md.j2``.
3. **Attempts**, up to ``max_attempts``:

   a. the agent runs in the project's container, with ``.git`` read-only, a time
      limit and a turn limit;
   b. any protected file it changed is restored and reported (ADR-0081);
   c. Ankor commits the attempt's changes, with the commit message the agent wrote
      at the end of its answer when it is valid, and the trailers ``Ankor-Task``,
      ``Ankor-Attempt`` and ``Agent``;
   d. ``ankor check`` runs from the host. If it passes, the task is done.
      Otherwise the next attempt continues the same session with only the errors
      (ADR-0080). The task also stops when the errors repeat (no progress), or
      when the total time or the cost budget is used up.

4. **Record** ``.ankor/tasks/<id>/`` (``task.json``, ``attempt-N.log``, ``summary.md``).
5. **Finish** (ADR-0055): with a person at the terminal, show what changed and ask
   whether to keep the branch, discard it or open a pull request; without one, open
   a pull request (a draft if the check failed) when the project has GitHub, or
   keep the branch.

No test calls a real agent: the agent and the check are replaced by fakes.
"""

import json
import os
import re
import time
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from ankor.commands.check import CheckRequest, in_dependency_order, run_steps, select_steps
from ankor.commands.common import Project, open_project
from ankor.errors import AnkorError
from ankor.options import GlobalOptions
from ankor.services import docker, github, prompts
from ankor.services.agent_settings import write_settings
from ankor.services.agents import AgentResult, build_command, load_adapter, parse_output
from ankor.services.git import commit_task, current_branch, git_user_name, has_changes, safe_git
from ankor.services.output import Output
from ankor.services.process import TIMED_OUT
from ankor.services.protected_files import oversized, restore, snapshot
from ankor.services.templates import make_environment

DEPTH_VARIABLE = "ANKOR_TASK_DEPTH"
PROMPT_TEMPLATE = Path(".ankor") / "prompts" / "task.md.j2"
WORKSPACE = "/workspace"  # where the project is mounted in the container


@dataclass(frozen=True)
class TaskRequest:
    """What was typed on the command line."""

    description: str | None = None
    file: Path | None = None
    issue: int | None = None
    agent: str | None = None
    max_attempts: int | None = None
    branch: str | None = None
    interactive: bool = False  # a person is at the terminal
    start: Path = Path()


@dataclass
class Attempt:
    """What happened in one attempt, as recorded in ``task.json``."""

    number: int
    duration: float
    cost_usd: float
    turns: int
    agent_stop: str
    check_passed: bool
    restored: list[str] = field(default_factory=list)


@dataclass
class TaskState:
    """Everything recorded about a task while it runs."""

    id: str
    request: str
    agent: str
    branch: str
    base: str  # the commit the branch started from
    original_branch: str = "main"  # where the person was before the task
    attempts: list[Attempt] = field(default_factory=list)
    status: str = "running"  # "passed", "failed"
    stop_reason: str = ""

    @property
    def cost(self) -> float:
        return sum(attempt.cost_usd for attempt in self.attempts)


def task_id(request: str, now: datetime | None = None) -> str:
    """A readable, sortable id: ``20261130-142501-add-a-sum-command``."""
    stamp = (now or datetime.now(UTC)).strftime("%Y%m%d-%H%M%S")
    words = re.sub(r"[^a-z0-9]+", "-", request.lower()).strip("-").split("-")
    return f"{stamp}-{'-'.join(words[:5])}".rstrip("-")


def read_request(request: TaskRequest) -> str:
    """The task text, from the description, a file or a GitHub issue (ADR-0054)."""
    sources = [request.description, request.file, request.issue]
    if sum(source is not None for source in sources) != 1:
        raise AnkorError("Give the task as text, with --file or with --issue (exactly one).")
    if request.file is not None:
        return request.file.read_text(encoding="utf-8").strip()
    if request.issue is not None:
        return github.issue_text(request.issue)
    return (request.description or "").strip()


# How the agent hands Ankor the commit message of its work: a fenced block at
# the end of its final answer. It is added by Ankor, not by the project's request
# template, because Ankor depends on the format.
COMMIT_INSTRUCTION = (
    "End your final answer with the commit message for your changes, in a block that "
    "starts with ```commit and ends with ```. Use Conventional Commits: a first line "
    "such as `feat: add the average of a list of numbers` (types: feat, fix, docs, test, "
    "refactor, perf, build, ci, chore), at most 72 characters, optionally followed by a "
    "blank line and a short body. Describe the whole change since the task began."
)
# The last ```commit block of the agent's answer.
COMMIT_BLOCK = re.compile(r"```commit[ \t]*\n(.*?)\n?```", re.DOTALL)
# A Conventional Commits subject line (ADR-0024).
CONVENTIONAL = re.compile(
    r"^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\([\w./-]+\))?!?: \S"
)
# A line Git could read as a trailer (`Key: value`); Git ignores case and allows
# spaces before the separator.
TRAILER = re.compile(r"^\s*[A-Za-z][A-Za-z0-9-]*\s*[:=]")
# Trailers only Ankor may write, wherever the agent puts them.
RESERVED_TRAILER = re.compile(r"^\s*(ankor-[a-z0-9-]*|agent)\s*[:=]", re.IGNORECASE)
MAX_SUBJECT = 72


def render_prompt(project: Path, request: str) -> str:
    """The first message to the agent, from the project's own template."""
    path = project / PROMPT_TEMPLATE
    if not path.is_file():
        raise AnkorError(f"The request template {PROMPT_TEMPLATE} is missing.")
    template = make_environment().from_string(path.read_text(encoding="utf-8"))
    return f"{template.render(request=request)}\n\n{COMMIT_INSTRUCTION}"


def commit_message(answer: str, fallback: str) -> str:
    """The commit message the agent wrote at the end of ``answer``, or ``fallback``.

    The agent's message is used only when its first line follows Conventional
    Commits and fits in :data:`MAX_SUBJECT` characters. Ankor adds the trailers
    itself, and the agent must not be able to forge ``Ankor-Task``, ``Ankor-Attempt``
    or ``Agent``: lines with those keys are removed anywhere in the message, and a
    final paragraph containing any trailer-shaped line is dropped.
    """
    blocks = COMMIT_BLOCK.findall(answer)
    if not blocks:
        return fallback
    # Lines with only spaces separate paragraphs for Git, so they become empty;
    # reserved trailers are removed wherever they are.
    lines = [
        "" if not line.strip() else line.rstrip()
        for line in blocks[-1].splitlines()
        if not RESERVED_TRAILER.match(line)
    ]
    paragraphs = [p for p in "\n".join(lines).split("\n\n") if p.strip()]
    # A final paragraph that is mostly trailers (Git reads it as the trailer block)
    # is dropped, so Ankor's trailers start a block of their own.
    while len(paragraphs) > 1 and any(TRAILER.match(line) for line in paragraphs[-1].splitlines()):
        paragraphs.pop()
    message = "\n\n".join(paragraph.strip("\n") for paragraph in paragraphs).strip()
    subject = message.splitlines()[0] if message else ""
    if not CONVENTIONAL.match(subject) or len(subject) > MAX_SUBJECT:
        return fallback
    return message


def container_environment(project: Path) -> dict[str, str]:
    """Variables for the agent's container.

    ``ANKOR_TASK_DEPTH`` stops nested tasks. The Git identity lets Git inside the
    container show who is working, although only Ankor commits.
    """
    name = git_user_name(project) or "Ankor agent"
    return {DEPTH_VARIABLE: "1", "GIT_AUTHOR_NAME": name, "GIT_COMMITTER_NAME": name}


def check_project(project: Project) -> tuple[bool, str]:
    """Run ``ankor check`` quietly; return whether it passed and the errors as text."""
    quiet = Output(GlobalOptions(json_output=True))  # records, prints nothing
    steps = in_dependency_order(select_steps(project.pack, project.config, CheckRequest()))
    passed = run_steps(project, steps, quiet)
    lines = []
    for step in quiet.steps:
        if step["status"] != "failed":
            continue
        lines.append(f"- step `{step['name']}` failed:")
        for error in step["errors"]:
            lines.append(f"  - {error['file']}:{error['line']}: {error['message']}")
        if not step["errors"] and step["details"]:
            lines += [f"  {line}" for line in step["details"].splitlines()]
    return passed, "\n".join(lines)


def follow_up(errors: str, restored: list[str]) -> str:
    """The message for the next attempt: only what is still wrong."""
    parts = [
        "`ankor check` failed after your changes. Fix these problems, then end your final "
        "answer with a new ```commit block describing this fix.",
        errors,
    ]
    if restored:
        parts.append(
            "These files may not be changed and were restored: "
            + ", ".join(restored)
            + ". If the task needs them changed, explain it in your final message instead."
        )
    return "\n\n".join(part for part in parts if part)


def run(options: GlobalOptions, request: TaskRequest, output: Output | None = None) -> int:
    """Run the task; return 0 when ``ankor check`` passes at the end."""
    output = output or Output(options)
    state = execute(request, output)
    result = {"task": state.id, "branch": state.branch} if state else {}
    ok = state is not None and state.status == "passed"
    output.finish(ok=ok, result=result)
    return 0 if ok else 1


def execute(request: TaskRequest, output: Output) -> TaskState | None:
    """Run the task and report its steps; return its state (None if it never started).

    Used by ``ankor task`` and by ``ankor new --describe``, which reports the
    task in the middle of its own output.
    """
    if os.environ.get(DEPTH_VARIABLE, "0") not in ("", "0"):
        output.error(AnkorError("ankor task cannot be started from inside another task."))
        return None
    try:
        project = open_project(request.start)
        state = prepare(project, request)
    except AnkorError as error:
        output.error(error)
        return None

    try:
        attempt_loop(project, state, request, output)
    except AnkorError as error:  # Docker stopped, Git failed…
        state.status, state.stop_reason = "failed", error.message
        output.error(error)
    record(project.path, state)
    finish_task(project, state, request, output)
    return state


def prepare(project: Project, request: TaskRequest) -> TaskState:
    """Check the working tree, create the branch and write the agent's settings."""
    text = read_request(request)
    if has_changes(project.path):
        raise AnkorError(
            "The project has uncommitted changes.",
            hint="Commit or stash them first, so the agent's changes stay separate.",
        )
    adapter_name = request.agent or project.config.agent.name
    load_adapter(adapter_name)  # fails early on an unknown agent
    identifier = task_id(text)
    base = safe_git(project.path, "rev-parse", "HEAD").stdout.strip()
    original = current_branch(project.path)
    branch = request.branch or f"agent/{identifier}"
    if request.branch:
        safe_git(project.path, "switch", "--quiet", branch)
    else:
        safe_git(project.path, "switch", "--quiet", "--create", branch)
    return TaskState(
        id=identifier,
        request=text,
        agent=adapter_name,
        branch=branch,
        base=base,
        original_branch=original,
    )


def attempt_loop(project: Project, state: TaskState, request: TaskRequest, output: Output) -> None:
    """Run attempts until the check passes or a limit stops the task."""
    limits = project.config.agent.limits
    max_attempts = request.max_attempts or project.config.agent.max_attempts
    adapter = load_adapter(state.agent)
    folder = project.path / ".ankor" / "tasks" / state.id
    folder.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    prompt = render_prompt(project.path, state.request)
    session: str | None = None
    previous_errors: str | None = None
    output.info(
        f"Task {state.id} on branch {state.branch}: up to {max_attempts} attempts, "
        f"{limits.attempt_timeout_minutes} min and {limits.max_turns} turns each, "
        f"{limits.task_timeout_minutes} min in total"
        + (f", budget ${limits.max_cost_usd:.2f}" if limits.max_cost_usd else "")
    )

    for number in range(1, max_attempts + 1):
        remaining = limits.task_timeout_minutes * 60 - (time.monotonic() - started)
        if remaining <= 0:
            state.status, state.stop_reason = "failed", "timeout"
            return
        protected = snapshot(project.path)
        if too_large := oversized(protected):
            raise AnkorError(
                "Protected files are too large to be checked: " + ", ".join(too_large) + ".",
                hint="Protected files are small configuration files; check them by hand.",
            )
        settings = write_settings(project.path, project.pack, project.config)
        command = build_command(
            adapter,
            prompt=prompt,
            max_turns=limits.max_turns,
            settings=f"{WORKSPACE}/{settings.as_posix()}",
            session_id=session,
        )
        run = docker.compose_run(
            project.path,
            command,
            container_env=container_environment(project.path),
            name=f"ankor-task-{state.id}-{number}",
            timeout=min(limits.attempt_timeout_minutes * 60, remaining),
            # The agent may read Git and Ankor's own folder but not change them
            # (ADR-0081): otherwise it could, for example, turn .ankor/tasks into
            # a link and make Ankor write its records over a file of the host.
            volumes=[
                f"{project.path / '.git'}:{WORKSPACE}/.git:ro",
                f"{project.path / '.ankor'}:{WORKSPACE}/.ankor:ro",
            ],
        )
        result: AgentResult = parse_output(adapter, run.stdout)
        if run.returncode == TIMED_OUT:
            result = AgentResult(False, session, 0.0, 0, "timed out", "timeout")

        # Before anything else runs on the host: undo changes to protected files.
        restored = restore(project.path, protected)
        (folder / f"attempt-{number}.log").write_text(run.stdout + run.stderr, encoding="utf-8")
        commit_task(
            project.path,
            commit_message(
                result.summary, f'chore(task): attempt {number} of "{first_line(state.request)}"'
            ),
            {"Ankor-Task": state.id, "Ankor-Attempt": str(number), "Agent": state.agent},
        )
        passed, errors = check_project(project)
        state.attempts.append(
            Attempt(
                number,
                run.duration,
                result.cost_usd,
                result.turns,
                result.stop_reason,
                passed,
                restored,
            )
        )
        details = f"agent: {result.stop_reason}, {result.turns} turns"
        if restored:
            details += f"; restored {', '.join(restored)}"
        output.step(
            f"attempt {number}",
            "ok" if passed else "failed",
            duration=run.duration,
            details=details,
        )

        if passed:
            state.status, state.stop_reason = "passed", "check passed"
            return
        if errors == previous_errors and not restored:
            state.status, state.stop_reason = "failed", "no progress"
            return
        budget = limits.max_cost_usd
        if budget is not None:
            if state.cost >= budget:
                state.status, state.stop_reason = "failed", "budget reached"
                return
            if state.cost >= 0.8 * budget:
                output.warning(f"80% of the cost budget used (${state.cost:.2f} of ${budget:.2f}).")
        previous_errors = errors
        session = result.session_id
        message = follow_up(errors, restored)
        # Without a session to continue, start again with the request and the errors.
        prompt = (
            message if session else f"{render_prompt(project.path, state.request)}\n\n{message}"
        )

    state.status, state.stop_reason = "failed", "attempts used up"


def first_line(text: str, width: int = 60) -> str:
    """The first line of ``text``, shortened for a commit message."""
    line = text.strip().splitlines()[0] if text.strip() else "task"
    return line if len(line) <= width else line[: width - 1] + "…"


def summary_text(state: TaskState) -> str:
    """The task summary, used in ``summary.md`` and in the pull request (ADR-0060)."""
    lines = [
        f"## Task `{state.id}`",
        "",
        f"**Request:** {state.request}",
        "",
        f"**Result:** {'`ankor check` passes' if state.status == 'passed' else 'not finished'}"
        f" ({state.stop_reason}). Agent: {state.agent}. Cost: ${state.cost:.2f}.",
        "",
        "| Attempt | Duration | Turns | Agent | Check | Restored files |",
        "|---|---|---|---|---|---|",
    ]
    for attempt in state.attempts:
        lines.append(
            f"| {attempt.number} | {attempt.duration:.0f}s | {attempt.turns} | {attempt.agent_stop}"
            f" | {'✓' if attempt.check_passed else '✗'} | {', '.join(attempt.restored) or '-'} |"
        )
    return "\n".join(lines) + "\n"


def record(project: Path, state: TaskState) -> None:
    """Write ``.ankor/tasks/<id>/task.json`` and ``summary.md`` (ADR-0060)."""
    folder = project / ".ankor" / "tasks" / state.id
    folder.mkdir(parents=True, exist_ok=True)
    data: dict[str, Any] = asdict(state)
    data["cost_usd"] = state.cost
    (folder / "task.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    (folder / "summary.md").write_text(summary_text(state), encoding="utf-8")


def finish_task(project: Project, state: TaskState, request: TaskRequest, output: Output) -> None:
    """Keep the branch, discard it or open a pull request (ADR-0055)."""
    original = state.original_branch
    changed = safe_git(project.path, "rev-list", "--count", f"{state.base}..HEAD").stdout.strip()
    if changed == "0":
        safe_git(project.path, "switch", "--quiet", original)
        if not request.branch:
            safe_git(project.path, "branch", "--quiet", "--delete", state.branch)
        output.info("The agent changed nothing; the branch was removed.")
        return

    has_github = project.config.github.enabled
    if request.interactive:
        stat = safe_git(project.path, "diff", "--stat", f"{state.base}..HEAD").stdout
        output.info(stat.rstrip())
        choices = ["keep", "discard", *(["pr"] if has_github else [])]
        choice = prompts.ask_choice(
            "Keep the branch, discard it or open a pull request?", choices, "keep"
        )
    else:
        choice = "pr" if has_github else "keep"

    if choice == "pr":
        safe_git(project.path, "push", "--quiet", "--no-verify", "-u", "origin", state.branch)
        url = github.create_pull_request(
            project.path,
            branch=state.branch,
            title=first_line(state.request, 70),
            body=summary_text(state),
            draft=state.status != "passed",
        )
        output.info(f"Pull request: {url}")
    safe_git(project.path, "switch", "--quiet", original)
    if choice == "discard":
        safe_git(project.path, "branch", "--quiet", "-D", state.branch)
        output.info(f"Discarded the branch {state.branch}.")
    elif choice == "keep":
        output.info(
            f"The agent's work is on the branch {state.branch} (git switch {state.branch})."
        )
