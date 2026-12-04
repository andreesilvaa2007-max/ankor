"""Command-line entry point.

This module is the "front desk" of Ankor: it turns the words typed in the terminal
into Python values and hands them to the right function in :mod:`ankor.commands`.
It contains no business logic (ADR-0008).

How a command reaches this file:

1. the shell finds the ``ankor`` executable in ``PATH`` (created from
   ``[project.scripts]`` in ``pyproject.toml``);
2. that executable starts Python and calls :func:`main`;
3. :func:`main` calls the Click group :func:`cli`, which reads ``sys.argv`` (the list
   of words typed, e.g. ``["run", "--json", "--", "12"]``), decides which
   subcommand was requested, converts the options and calls the matching function.
"""

import sys
from pathlib import Path

import click

from ankor import __version__

# Imported under another name so it does not clash with the `run` function below:
# `run` is the terminal-facing function, `run_command.run` does the actual work.
from ankor.commands import agent as agent_command
from ankor.commands import check as check_command
from ankor.commands import doctor as doctor_command
from ankor.commands import new as new_command
from ankor.commands import run as run_command
from ankor.commands import shell as shell_command
from ankor.commands import task as task_command
from ankor.errors import AnkorError
from ankor.options import GlobalOptions, common_options
from ankor.services.host_user import running_as_root


# `@click.group` turns `cli` into a command that has subcommands (`ankor run`,
# `ankor shell`, …). Its docstring is the text shown by `ankor --help`.
# `help_option_names` makes `-h` work as well as `--help`.
@click.group(context_settings={"help_option_names": ["-h", "--help"]})
# Adds `--version` / `-V`, which prints e.g. "ankor, version 0.1.0" and exits.
@click.version_option(__version__, "--version", "-V", prog_name="ankor")
def cli() -> None:
    """Create and verify software projects, and orchestrate coding agents."""
    # Runs before every subcommand, including its --help; only `ankor --help` and
    # `ankor --version` are answered before it.
    if running_as_root():
        raise AnkorError(
            "ankor must not run as root (for example with sudo).",
            hint="Run it as your own user. If Docker refuses you, add yourself to the docker "
            "group: `sudo usermod -aG docker $USER`, then log out and back in.",
        )


def split_tools(
    context: click.Context, parameter: click.Parameter, value: str | None
) -> tuple[str, ...] | None:
    """Click callback: turn ``--analysis "a, b"`` into ``("a", "b")``."""
    if value is None:
        return None
    return tuple(tool.strip() for tool in value.split(",") if tool.strip())


@cli.command()
@common_options
@click.argument("name")
@click.option("--lang", help="Language pack, for example java.")
@click.option("--package", help="Java package (default derived from NAME).")
@click.option(
    "--license",
    "license_",  # `license` is a Python built-in, so the parameter gets another name
    type=click.Choice(["mit", "apache-2.0", "gpl-3.0", "none"]),
    help="Project licence (default: none).",
)
@click.option("--analysis-profile", help="Static analysis profile: basic, recommended or strict.")
@click.option(
    "--analysis",
    "analysis_tools",
    callback=split_tools,
    help="Comma-separated analysis tools, instead of a profile.",
)
# `IntRange` rejects values outside 0-100 before the command runs.
@click.option("--coverage-lines", type=click.IntRange(0, 100), help="Minimum line coverage (%).")
@click.option(
    "--coverage-branches", type=click.IntRange(0, 100), help="Minimum branch coverage (%)."
)
@click.option("--no-input", is_flag=True, help="Never ask; use defaults for missing values.")
@click.option("--no-git", is_flag=True, help="Do not create a Git repository.")
@click.option("--no-docker", is_flag=True, help="Do not build the image (and skip the check).")
@click.option("--skip-check", is_flag=True, help="Do not run the first ankor check.")
@click.option(
    "--github", is_flag=True, help="Create a private GitHub repository, push and protect main."
)
@click.option("--public", is_flag=True, help="With --github: make the repository public.")
@click.option(
    "--describe",
    metavar="TEXT",
    help="What the program should do: the project's agent writes it after the first check.",
)
def new(
    json_output: bool,
    verbose: bool,
    debug: bool,
    name: str,
    lang: str | None,
    package: str | None,
    license_: str | None,
    analysis_profile: str | None,
    analysis_tools: tuple[str, ...] | None,
    coverage_lines: int | None,
    coverage_branches: int | None,
    no_input: bool,
    no_git: bool,
    no_docker: bool,
    skip_check: bool,
    github: bool,
    public: bool,
    describe: str | None,
) -> None:
    """Create a new project called NAME in the current folder.

    Missing values are asked for, unless --no-input is given, for example:

        ankor new notas --lang java --no-input
    """
    options = GlobalOptions(json_output=json_output, verbose=verbose, debug=debug)
    request = new_command.NewRequest(
        name=name,
        lang=lang,
        package=package,
        license=license_,
        analysis_profile=analysis_profile,
        analysis_tools=analysis_tools,
        coverage_lines=coverage_lines,
        coverage_branches=coverage_branches,
        # Without a terminal (CI, an agent) nobody can answer, so never ask.
        no_input=no_input or not sys.stdin.isatty(),
        no_git=no_git,
        no_docker=no_docker,
        skip_check=skip_check,
        github=github,
        public=public,
        describe=describe,
        interactive=sys.stdin.isatty(),
    )
    raise SystemExit(new_command.run(options, request))


@cli.command()
@common_options
@click.option("--fast", is_flag=True, help="Run only the fast steps (formatting, conventions).")
@click.option("--step", "step_name", metavar="NAME", help="Run only the step called NAME.")
def check(json_output: bool, verbose: bool, debug: bool, fast: bool, step_name: str | None) -> None:
    """Verify the project: formatting, analysis, build, tests and coverage.

    Each step runs inside the project's container. Steps that depend on a failed
    step are skipped. The exit code is 0 only when every step passed.
    """
    options = GlobalOptions(json_output=json_output, verbose=verbose, debug=debug)
    request = check_command.CheckRequest(fast=fast, step=step_name)
    raise SystemExit(check_command.run(options, request))


# `@cli.command` registers `run` as a subcommand of the `cli` group.
# `ignore_unknown_options` stops Click from rejecting options meant for the program.
@cli.command(context_settings={"ignore_unknown_options": True})
@common_options
# `nargs=-1` accepts any number of arguments; `UNPROCESSED` passes them through
# untouched. Together they let `ankor run -- 12 15 18` forward "12 15 18" to the
# program. `--` is the Unix convention for "what follows are not my options".
@click.argument("args", nargs=-1, type=click.UNPROCESSED)
def run(json_output: bool, verbose: bool, debug: bool, args: tuple[str, ...]) -> None:
    """Build and run the project's program inside its container.

    Arguments after -- are passed to the program, for example:

        ankor run -- 12 15 18
    """
    # Click passes each option as a parameter with the same name. They are bundled
    # into one object so commands receive a single, typed value.
    options = GlobalOptions(json_output=json_output, verbose=verbose, debug=debug)
    # The keyboard is attached to the program only when a person is at a terminal;
    # in CI or a pipe, Docker would refuse to allocate one.
    request = run_command.RunRequest(args=args, interactive=sys.stdin.isatty())
    # `SystemExit(code)` ends the process with the program's exit code (0 = success),
    # which matters for scripts, hooks and CI.
    raise SystemExit(run_command.run(options, request))


@cli.command()
@common_options
def shell(json_output: bool, verbose: bool, debug: bool) -> None:
    """Open a shell inside the project's container (leave it with `exit`)."""
    options = GlobalOptions(json_output=json_output, verbose=verbose, debug=debug)
    raise SystemExit(shell_command.run(options))


@cli.command()
@common_options
@click.argument("description", required=False)
@click.option(
    "--file",
    "file",
    type=click.Path(exists=True, path_type=Path),
    help="Read the task from a file.",
)
@click.option("--issue", type=int, help="Read the task from GitHub issue N.")
@click.option("--agent", "agent_name", help="Agent adapter (default: from .ankor.yaml).")
@click.option("--max-attempts", type=click.IntRange(1, 20), help="Attempts before giving up.")
@click.option("--branch", help="Work on this existing branch instead of a new one.")
def task(
    json_output: bool,
    verbose: bool,
    debug: bool,
    description: str | None,
    file: Path | None,
    issue: int | None,
    agent_name: str | None,
    max_attempts: int | None,
    branch: str | None,
) -> None:
    """Let the project's agent do a task, verify it with ankor check and keep the result.

    For example:

        ankor task "Add a command that prints the average of the numbers given"
    """
    options = GlobalOptions(json_output=json_output, verbose=verbose, debug=debug)
    request = task_command.TaskRequest(
        description=description,
        file=file,
        issue=issue,
        agent=agent_name,
        max_attempts=max_attempts,
        branch=branch,
        interactive=sys.stdin.isatty(),
    )
    raise SystemExit(task_command.run(options, request))


@cli.command()
@common_options
@click.option(
    "--agent",
    "check_agent",
    is_flag=True,
    help="Also check the agent's login (starts the container).",
)
def doctor(json_output: bool, verbose: bool, debug: bool, check_agent: bool) -> None:
    """Check what Ankor needs (Docker, Git, the project) and how to fix it."""
    options = GlobalOptions(json_output=json_output, verbose=verbose, debug=debug)
    raise SystemExit(doctor_command.run(options, check_agent=check_agent))


@cli.group()
def agent() -> None:
    """Log the project's coding agent in and check its login."""


@agent.command("login")
@common_options
def agent_login(json_output: bool, verbose: bool, debug: bool) -> None:
    """Log the agent in inside the project's container (once per project)."""
    options = GlobalOptions(json_output=json_output, verbose=verbose, debug=debug)
    raise SystemExit(agent_command.login(options))


@agent.command("status")
@common_options
def agent_status(json_output: bool, verbose: bool, debug: bool) -> None:
    """Show whether the agent is logged in inside the project's container."""
    options = GlobalOptions(json_output=json_output, verbose=verbose, debug=debug)
    raise SystemExit(agent_command.status(options))


def debug_requested(words: list[str]) -> bool:
    """Whether ``--debug`` was typed as an Ankor option.

    ``main`` cannot use the value Click parsed (that happened inside ``cli()``), so
    it looks at the raw words. Words after ``--`` belong to the user's program
    (``ankor run -- --debug``) and are ignored.
    """
    if "--" in words:
        words = words[: words.index("--")]  # keep only the words before "--"
    return "--debug" in words


def main() -> None:
    """Run the command-line interface (called by the ``ankor`` executable)."""
    try:
        cli()
    except AnkorError as error:
        if debug_requested(sys.argv[1:]):
            raise  # `raise` alone re-raises the error: Python prints the full traceback
        # An expected failure the user can fix (ADR-0051): print the message and the
        # hint on stderr and exit with code 1, without a Python traceback.
        click.echo(f"Error: {error.message}", err=True)
        if error.hint:
            click.echo(f"  → {error.hint}", err=True)
        raise SystemExit(1) from error
    except NotImplementedError as error:
        # Commands that are not implemented yet raise NotImplementedError; show a
        # short message on stderr (`err=True`) instead of a Python traceback.
        click.echo(f"Not implemented yet: {error}", err=True)
        raise SystemExit(2) from error
