"""Options shared by every command: ``--json``, ``--verbose`` and ``--debug``.

Every Ankor command accepts the same three output options (ADR-0023, ADR-0051).
Instead of repeating three ``@click.option`` decorators on every command, commands
use the single ``@common_options`` decorator defined here, and receive the values
bundled in a :class:`GlobalOptions` object.
"""

from collections.abc import Callable
from dataclasses import dataclass

import click


# A dataclass is a class that only holds data: Python generates the constructor,
# equality (`==`) and a readable representation automatically.
# `frozen=True` makes instances read-only after creation, so a command cannot
# accidentally change the options it was given.
@dataclass(frozen=True)
class GlobalOptions:
    """Output and diagnostics options accepted by every command."""

    json_output: bool = False  # --json: print machine-readable JSON
    verbose: bool = False  # --verbose / -v: show each external command and its output
    debug: bool = False  # --debug: show full tracebacks instead of friendly errors


# `[F: Callable[..., object]]` is Python 3.12 generic syntax: the decorator accepts
# any function `F` and returns a function of the same type, so type checkers still
# know the exact signature of the decorated command.
def common_options[F: Callable[..., object]](command: F) -> F:
    """Add ``--json``, ``--verbose`` and ``--debug`` to a Click command.

    ``click.option(...)`` returns a decorator; calling it on ``command`` is exactly
    what writing ``@click.option(...)`` above the function does. Options are added
    in reverse order because each decorator wraps the previous result, and Click
    lists options in the order they end up being applied.
    """
    command = click.option(
        "--debug",
        is_flag=True,  # a flag takes no value: present means True, absent means False
        help="Show full tracebacks instead of friendly error messages.",
    )(command)
    command = click.option(
        "--verbose",
        "-v",  # short alias
        is_flag=True,
        help="Show every external command and its output.",
    )(command)
    command = click.option(
        "--json",
        "json_output",  # parameter name in Python; avoids shadowing the `json` module
        is_flag=True,
        help="Print machine-readable JSON instead of human-readable output.",
    )(command)
    return command
