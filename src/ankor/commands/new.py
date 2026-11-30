"""``ankor new``: create a project from a language pack (ADR-0014, ADR-0016).

The command runs in two phases:

1. **resolve the choices** (:func:`resolve_choices`): every value comes from a
   command-line option when given; otherwise the user is asked, unless
   ``--no-input`` was passed, in which case the pack's default is used. The result
   is a validated :class:`~ankor.models.project_config.ProjectConfig`;
2. **create the project** (:func:`run`): render the pack template, write
   ``.ankor.yaml`` and, unless ``--no-git``, create the Git repository with a first
   commit. Each step is reported with ✓/✗ through
   :class:`~ankor.services.output.Output`.

After that, :func:`finish_setup` installs the Git hooks, builds the project's
image and runs a first ``ankor check`` (ADR-0016). With ``--github`` it also
creates the GitHub repository.
"""

import re
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, get_args

from ankor import __version__
from ankor.commands import task as task_command
from ankor.commands.check import (
    CheckRequest,
    in_dependency_order,
    run_steps,
    select_steps,
    summary,
)
from ankor.commands.common import fill_placeholders, open_project
from ankor.errors import AnkorError
from ankor.models.pack import Pack
from ankor.models.project_config import (
    AnalysisChoice,
    GitHubSettings,
    License,
    ProjectConfig,
)
from ankor.options import GlobalOptions
from ankor.services import docker, github, prompts
from ankor.services.agents import load_adapter
from ankor.services.config_files import write_yaml_model
from ankor.services.git import commit_all, git_user_name, github_username, init_repository
from ankor.services.hooks import install_hooks
from ankor.services.host_user import write_ids_to_env_file
from ankor.services.licenses import license_text
from ankor.services.logs import configure_logging
from ankor.services.output import Output
from ankor.services.packs import LoadedPack, discover_packs, load_pack
from ankor.services.process import run_command
from ankor.services.templates import render_tree

# Same rule as `ProjectInfo.name`, checked first so the error names the argument.
NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z0-9_-]*$")
DEFAULT_PACK = "java"
CUSTOM_PROFILE = "custom"  # recorded when tools are picked with --analysis
CONFIG_FILE = ".ankor.yaml"
# Claude Code version installed in generated images (see the pack's Dockerfile).
# Kept here until the agent adapter of ADR-0053 owns it.
CLAUDE_CODE_VERSION = "2.1.331"
# Where generated files point readers for more detail: Ankor's reference pages.
DOCS_URL = "https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/reference"
CONFIG_HEADER = f"Ankor project configuration, written by `ankor new`:\n{DOCS_URL}/ankor-yaml.md"


@dataclass(frozen=True)
class NewRequest:
    """What was typed on the command line; ``None`` means "not given"."""

    name: str
    lang: str | None = None
    package: str | None = None
    license: str | None = None
    analysis_profile: str | None = None
    analysis_tools: tuple[str, ...] | None = None
    coverage_lines: int | None = None
    coverage_branches: int | None = None
    no_input: bool = False
    no_git: bool = False
    no_docker: bool = False
    skip_check: bool = False
    interactive: bool = False  # a person is at the terminal (used by --describe's task)
    github: bool = False  # create a GitHub repository (ADR-0016)
    describe: str | None = None  # what the program should do: the agent writes it (ADR-0029)
    public: bool = False  # make that repository public instead of private
    parent: Path = Path()  # folder in which the project folder is created


def package_segment(text: str) -> str:
    """Turn ``text`` into a valid package segment: ``my-App`` → ``myapp``.

    A segment may only contain lower-case letters, digits and ``_``, so any other
    character is removed. The result may still be invalid (empty, or starting
    with a digit); callers check it.
    """
    return re.sub(r"[^a-z0-9_]", "", text.lower())


def default_package(name: str, github_user: str | None) -> str:
    """Suggest a Java package for project ``name``.

    The Java convention is a reversed domain name followed by the project
    (``pt.ulisboa.fc.notas``). People without a domain use their GitHub account:
    ``io.github.<username>.<project>``, the rule Maven Central applies to
    GitHub-based projects. Without a usable username the placeholder
    ``com.example`` is used.
    """
    project = package_segment(name)
    user = package_segment(github_user or "")
    # Each segment must start with a letter, so a username such as "123abc" is unusable.
    if user[:1].isalpha():
        return f"io.github.{user}.{project}"
    return f"com.example.{project}"


def resolve_choices(
    request: NewRequest, now: datetime | None = None
) -> tuple[LoadedPack, ProjectConfig]:
    """Combine options, answers and defaults into the project's configuration.

    Raises :class:`AnkorError` for an invalid name, unknown pack, unknown profile
    or tool, or any value the configuration model rejects.
    """
    if not NAME_PATTERN.match(request.name):
        raise AnkorError(
            f"Invalid project name '{request.name}'.",
            hint="Use letters, digits, '-' and '_', starting with a letter (for example: notas).",
        )
    ask = not request.no_input

    # 1. Language pack.
    lang = request.lang
    if lang is None:
        available = sorted(discover_packs())
        default = DEFAULT_PACK if DEFAULT_PACK in available else (available or [DEFAULT_PACK])[0]
        lang = prompts.ask_choice("Language", available, default) if ask and available else default
    loaded = load_pack(lang)
    pack = loaded.pack

    # 2. Package (only for packs that use one, such as Java).
    package = None
    if pack.uses_package:
        package = request.package
        if package is None:
            # `parent` is used as the folder for `git config`, because the project
            # folder does not exist yet; it reads the user's global settings anyway.
            suggestion = default_package(request.name, github_username(request.parent))
            package = prompts.ask_text("Package", suggestion) if ask else suggestion

    # 3. Licence.
    license_choices = list(get_args(License))  # the values allowed by the model
    license_ = request.license
    if license_ is None:
        license_ = prompts.ask_choice("Licence", license_choices, "none") if ask else "none"

    # 4. Static analysis.
    analysis = resolve_analysis(pack, request, ask)

    # 5. Coverage thresholds; the pack provides the defaults (ADR-0036).
    lines = request.coverage_lines
    if lines is None:
        default_lines = pack.coverage.lines
        lines = (
            prompts.ask_percentage("Minimum line coverage (%)", default_lines)
            if ask
            else default_lines
        )
    branches = request.coverage_branches
    if branches is None:
        default_branches = pack.coverage.branches
        branches = (
            prompts.ask_percentage("Minimum branch coverage (%)", default_branches)
            if ask
            else default_branches
        )

    # Building the model validates everything again (package format, licence…).
    # `model_validate` on plain data is used so that Pydantic reports which field
    # is wrong instead of a Python type error.
    data: dict[str, Any] = {
        "ankor_version": __version__,
        "created_at": (now or datetime.now(UTC)).replace(microsecond=0),
        "project": {"name": request.name, "package": package},
        "pack": pack.name,
        "license": license_,
        "analysis": analysis.model_dump() if analysis else None,
        "coverage": {"lines": lines, "branches": branches},
    }
    try:
        config = ProjectConfig.model_validate(data)
    except ValueError as error:  # pydantic.ValidationError is a ValueError
        raise AnkorError(f"Invalid project options:\n{error}") from error
    return loaded, config


def resolve_analysis(pack: Pack, request: NewRequest, ask: bool) -> AnalysisChoice | None:
    """Pick the analysis tools: ``--analysis`` wins, then the profile (ADR-0040)."""
    if pack.analysis is None:
        return None
    offered = pack.analysis

    if request.analysis_tools is not None:
        unknown = sorted(set(request.analysis_tools) - set(offered.tools))
        if unknown:
            raise AnkorError(
                f"Unknown analysis tools: {', '.join(unknown)}.",
                hint=f"The {pack.name} pack offers: {', '.join(offered.tools)}.",
            )
        # Keep the pack's order so generated files do not depend on typing order.
        tools = [tool for tool in offered.tools if tool in request.analysis_tools]
        return AnalysisChoice(profile=CUSTOM_PROFILE, tools=tools)

    profile = request.analysis_profile
    if profile is None:
        default = offered.default_profile
        profile = (
            prompts.ask_choice("Analysis profile", list(offered.profiles), default)
            if ask
            else default
        )
    if profile not in offered.profiles:
        raise AnkorError(
            f"Unknown analysis profile '{profile}'.",
            hint=f"Profiles of the {pack.name} pack: {', '.join(offered.profiles)}.",
        )
    return AnalysisChoice(profile=profile, tools=list(offered.profiles[profile]))


def class_name(name: str) -> str:
    """Turn a project name into a Java class name: ``gestor-de-notas`` → ``GestorDeNotas``.

    Java classes are written in PascalCase: the name is split at ``-`` and ``_``
    and each part starts with a capital letter. Runs of capital letters are then
    shortened to one (``p-strict`` → ``Pstrict``, ``myAPI`` → ``MyApi``), because
    the Google naming rule in the generated Checkstyle configuration rejects
    consecutive capitals; the generated class must pass the project's own checks.
    """
    parts = re.split(r"[-_]+", name)
    joined = "".join(part[:1].upper() + part[1:] for part in parts if part)
    # "PStrict" → "Pstrict": keep the first capital of a run, lower the rest.
    return re.sub(r"([A-Z])([A-Z]+)", lambda m: m.group(1) + m.group(2).lower(), joined)


def copyright_holder(request: NewRequest) -> str:
    """The name written in the licence: Git's ``user.name``, or a neutral fallback."""
    name = git_user_name(request.parent)
    return name or f"The {request.name} authors"


def template_context(config: ProjectConfig, pack: Pack | None = None) -> dict[str, Any]:
    """The values templates can use, for example ``{{ project.name }}``.

    ``package_path`` turns ``pt.ulisboa.notas`` into ``pt/ulisboa/notas`` for folder
    names; ``tools`` is the list of enabled analysis tools, so a template can write
    ``{% if "spotless" in tools %}``. ``check_commands`` lists, for each check step
    of the pack whose tool is enabled, the command that runs it inside the
    container: ``AGENTS.md`` gives them to agents, which cannot run ``ankor``
    there (ADR-0080).
    """
    package = config.project.package or ""
    enabled = set(config.analysis.tools) if config.analysis else set()
    check_commands = [
        {"name": step.name, "command": " ".join(fill_placeholders(step.command, config))}
        for step in (pack.steps if pack else [])
        if step.tool is None or step.tool in enabled
    ]
    return {
        "config": config,
        "project": config.project,
        "package_path": package.replace(".", "/"),
        "class_name": class_name(config.project.name),
        # Python module name: `gestor-de-notas` → `gestor_de_notas`.
        "module_name": re.sub(r"[^a-z0-9_]", "_", config.project.name.lower()),
        "check_commands": check_commands,
        "tools": config.analysis.tools if config.analysis else [],
        "coverage": config.coverage,
        "license": config.license,
        "year": config.created_at.year,
        "ankor_version": config.ankor_version,
        "claude_code_version": CLAUDE_CODE_VERSION,
        "docs_url": f"{DOCS_URL}/files",
    }


def run(options: GlobalOptions, request: NewRequest, output: Output | None = None) -> int:
    """Create the project described by ``request``; return the exit code."""
    output = output or Output(options)
    configure_logging(options, log_dir=None, command="new")
    target = request.parent / request.name
    try:
        if target.exists() and any(target.iterdir()):
            raise AnkorError(
                f"The folder {target} already exists and is not empty.",
                hint="Choose another name, or remove the folder first.",
            )
        loaded, config = resolve_choices(request)
        repo = None
        if request.github:
            if request.no_git:
                raise AnkorError("--github needs the Git repository; remove --no-git.")
            # The repository is recorded in .ankor.yaml before the first commit,
            # so the project knows it has one (ADR-0016).
            repo = f"{github.logged_in_user()}/{request.name}"
            config = config.model_copy(update={"github": GitHubSettings(enabled=True, repo=repo)})

        files = render_tree(
            loaded.template_dir,
            target,
            template_context(config, loaded.pack),
            loaded.pack.copy_only,
        )
        write_yaml_model(target / CONFIG_FILE, config, header=CONFIG_HEADER)
        files.append(Path(CONFIG_FILE))
        text = license_text(
            config.license, year=config.created_at.year, holder=copyright_holder(request)
        )
        if text is not None:
            (target / "LICENSE").write_text(text, encoding="utf-8")
            files.append(Path("LICENSE"))
        output.step("files", "ok", details=f"{len(files)} files from the {loaded.pack.name} pack")
        for command in loaded.pack.prepare:
            # For example `uv lock`: files the pack's tools must generate before
            # the first commit, so later commands never change them by themselves.
            prepared = run_command(command, cwd=target)
            if not prepared.ok:
                raise AnkorError(
                    f"{' '.join(command)} failed:\n{summary(prepared.stdout + prepared.stderr)}",
                    hint=f"Run `{' '.join(command)}` in {target} by hand, then commit.",
                )
            output.step("prepare", "ok", details=" ".join(command))
        # `.env` is ignored by Git, so it is written after the files and never committed.
        if write_ids_to_env_file(target):
            output.step("user ids", "ok", details=".env: the container runs with your user id")

        if request.no_git:
            output.step("git", "skipped", details="--no-git")
        else:
            init_repository(target)
            commit = commit_all(
                target, f"chore: create {config.project.name} with Ankor {__version__}"
            )
            output.step("git", "ok", details=f"repository on main, first commit {commit[:7]}")
    except AnkorError as error:
        # Expected failures are shown here (and not only by `main`) so that JSON
        # mode still prints its document. Files already created are kept: a failed
        # later step never deletes the project (ADR-0016).
        output.error(error)
        output.finish(ok=False, result={"path": str(target)})
        return 1

    ok = finish_setup(target, request, output, repo=repo)

    output.info(f"Created {target}")
    # An agent that ran `ankor new` may not load the new project's CLAUDE.md in the
    # middle of its session, so it is told where the instructions are (ADR-0023).
    output.info(f"Agents: read {target / 'AGENTS.md'} before working on the project.")
    output.finish(ok=ok, result={"path": str(target), "pack": config.pack})
    return 0 if ok else 1


def finish_setup(
    target: Path, request: NewRequest, output: Output, repo: str | None = None
) -> bool:
    """The optional last steps of ADR-0016: Git hooks, image, GitHub and a first check.

    Each step can be turned off (``--no-git``, ``--no-docker``, ``--skip-check``);
    the GitHub step only runs with ``--github``.
    A failing step is reported with how to do it by hand, the following steps
    that need it are skipped, and the project is never deleted. Returns whether
    every step that ran passed.
    """
    ok = True
    checked_green = False  # whether the first `ankor check` ran and passed

    # 1. Git hooks (pre-commit), which need the Git repository.
    if request.no_git:
        output.step("hooks", "skipped", details="needs git (--no-git)")
    else:
        try:
            install_hooks(target)
            output.step("hooks", "ok", details="pre-commit, commit-msg and pre-push")
        except AnkorError as error:
            ok = False
            output.step(
                "hooks", "failed", details=f"{summary(error.message)}\n{error.hint or ''}".strip()
            )

    # 2. The project's image, so later commands start quickly.
    image_ready = False
    if request.no_docker:
        output.step("image", "skipped", details="--no-docker")
    else:
        try:
            build = docker.compose_build(target)
            image_ready = build.ok
            if build.ok:
                output.step("image", "ok", duration=build.duration)
            else:
                ok = False
                output.step(
                    "image",
                    "failed",
                    duration=build.duration,
                    details=summary(build.stdout + build.stderr)
                    + "\nBuild it later with `docker compose build` in the project folder.",
                )
        except AnkorError as error:  # Docker missing or not running
            ok = False
            output.step("image", "failed", details=f"{error.message} {error.hint or ''}".strip())

    # 3. The GitHub repository, when --github was given: create, push, protect.
    if repo is not None:
        ok = publish_on_github(target, repo, request.public, output) and ok

    # 4. A first `ankor check`: an agent can only judge its own work if the
    #    starting point is verifiably green (ADR-0016).
    if request.skip_check:
        output.step("check", "skipped", details="--skip-check")
    elif not image_ready:
        output.step("check", "skipped", details="needs the image")
    else:
        output.info("First ankor check:")
        try:
            project = open_project(target)
            steps = in_dependency_order(select_steps(project.pack, project.config, CheckRequest()))
            checked_green = run_steps(project, steps, output)
            ok = checked_green and ok
        except AnkorError as error:
            ok = False
            output.error(error)

    # 5. With --describe, the agent replaces the starting point with the domain
    #    code (ADR-0012, ADR-0029), through an ordinary `ankor task`.
    if request.describe:
        if not checked_green:
            output.step("describe", "skipped", details="needs a passing first check")
        else:
            ok = describe_project(target, request, output) and ok
    return ok


def describe_request(description: str) -> str:
    """The task given to the agent for ``ankor new --describe``.

    The starting point differs per pack (a class in Java, a module in Python);
    ``AGENTS.md`` names it, so the request points there.
    """
    return (
        "Create the program described below in this new project. Replace the starting point "
        "Ankor created and its test (listed under Structure in AGENTS.md) with the real "
        "program: rename, change or delete them. Write tests for the new code, and keep "
        f"`ankor check` passing.\n\nDescription: {description}"
    )


def describe_project(target: Path, request: NewRequest, output: Output) -> bool:
    """Run ``ankor task`` with the description; return whether its check passed.

    The agent must be logged in first (``ankor agent login``); otherwise the step
    is skipped with the commands to run by hand.
    """
    project = open_project(target)
    adapter = load_adapter(project.config.agent.name)
    status = docker.compose_run(target, adapter.status)
    task_text = describe_request(request.describe or "")
    if not status.ok:
        output.step(
            "describe",
            "skipped",
            details="the agent is not logged in: run `ankor agent login`, then "
            f'`ankor task "{request.describe}"` in the project folder',
        )
        return True  # the project itself is fine
    output.info("The agent writes the program from the description:")
    state = task_command.execute(
        task_command.TaskRequest(
            description=task_text, interactive=request.interactive, start=target
        ),
        output,
    )
    return state is not None and state.status == "passed"


def publish_on_github(target: Path, repo: str, public: bool, output: Output) -> bool:
    """Create the GitHub repository, push main and protect it; return whether it worked.

    A plan that does not allow protecting a private repository is only a
    warning: the repository exists and the code is pushed.
    """
    try:
        github.create_repository(target, repo, public=public)
        github.push_main(target)
        visibility = "public" if public else "private"
        output.step("github", "ok", details=f"https://github.com/{repo} ({visibility})")
        if github.protect_main(repo):
            output.step("protection", "ok", details="main: pull requests and a passing CI")
        else:
            output.step(
                "protection",
                "warning",
                details="GitHub only protects private repositories on paid plans; "
                "main is not protected (use --public, or a paid plan)",
            )
    except AnkorError as error:
        output.step("github", "failed", details=f"{error.message}\n{error.hint or ''}".strip())
        return False
    return True
