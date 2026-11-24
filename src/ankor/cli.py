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

import click

from ankor import __version__

# Imported under another name so it does not clash with the `run` function below:
# `run` is the terminal-facing function, `run_command.run` does the actual work.
from ankor.commands import run as run_command
from ankor.errors import AnkorError
from ankor.options import GlobalOptions, common_options


# `@click.group` turns `cli` into a command that has subcommands (`ankor run`,
# `ankor shell`, …). Its docstring is the text shown by `ankor --help`.
# `help_option_names` makes `-h` work as well as `--help`.
@click.group(context_settings={"help_option_names": ["-h", "--help"]})
# Adds `--version` / `-V`, which prints e.g. "ankor, version 0.1.0" and exits.
@click.version_option(__version__, "--version", "-V", prog_name="ankor")
def cli() -> None:
    """Create and verify software projects, and orchestrate coding agents."""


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
    # `SystemExit(code)` ends the process with the program's exit code (0 = success),
    # which matters for scripts, hooks and CI.
    raise SystemExit(run_command.run(options, args))


def main() -> None:
    """Run the command-line interface (called by the ``ankor`` executable)."""
    try:
        cli()
    except AnkorError as error:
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
