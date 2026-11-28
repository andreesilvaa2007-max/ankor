"""Everything Ankor prints for the user, in human or JSON form (ADR-0015, ADR-0023).

Commands never call ``print`` directly. They tell an :class:`Output` *what*
happened (a step passed, a warning, the final result) and the output decides *how*
to show it:

* human mode (default): coloured text with Rich, status symbols ✓/✗/-/⚠, errors
  on stderr;
* JSON mode (``--json``): nothing is printed while the command runs; at the end,
  one JSON document on stdout describes everything, so agents and CI can parse it.

Keeping this in one place means every command gets ``--json`` for free and the
human output looks the same everywhere.
"""

import json
from dataclasses import dataclass, field
from typing import Any

from rich.console import Console
from rich.markup import escape

from ankor.errors import AnkorError
from ankor.options import GlobalOptions

# Errors listed under a failed step in human mode (JSON mode lists all of them).
MAX_ERRORS_SHOWN = 5

# Symbol and colour shown in human mode for each step status.
STATUS_STYLES: dict[str, tuple[str, str]] = {
    "ok": ("✓", "green"),
    "failed": ("✗", "red"),
    "skipped": ("-", "dim"),
    "warning": ("⚠", "yellow"),
}


@dataclass
class Output:
    """Collects and shows the results of one command run."""

    options: GlobalOptions
    # Rich consoles for normal output (stdout) and errors (stderr). They can be
    # replaced in tests to capture what would be printed.
    console: Console = field(default_factory=Console)
    err_console: Console = field(default_factory=lambda: Console(stderr=True))
    # What JSON mode will print at the end; human mode records it too, harmlessly.
    steps: list[dict[str, Any]] = field(default_factory=list)
    messages: list[dict[str, str]] = field(default_factory=list)

    @property
    def json_mode(self) -> bool:
        """Whether ``--json`` was requested."""
        return self.options.json_output

    def info(self, message: str) -> None:
        """Show a plain informational line."""
        self.messages.append({"level": "info", "message": message})
        if not self.json_mode:
            self.console.print(escape(message))

    def warning(self, message: str) -> None:
        """Show a warning: something the user should know, but not a failure."""
        self.messages.append({"level": "warning", "message": message})
        if not self.json_mode:
            self.err_console.print(f"[yellow]⚠ {escape(message)}[/yellow]")

    def step(
        self,
        name: str,
        status: str,
        *,
        duration: float | None = None,
        details: str = "",
        errors: list[dict[str, Any]] | None = None,
    ) -> None:
        """Record the result of one step, e.g. ``step("tests", "ok", duration=4.2)``.

        ``status`` is one of ``ok``, ``failed``, ``skipped`` or ``warning``.
        ``errors`` lists problems found by the step, each with ``file``, ``line``
        and ``message``; human mode shows the first few under the step.
        """
        if status not in STATUS_STYLES:
            raise ValueError(f"unknown step status: {status!r}")
        self.steps.append(
            {
                "name": name,
                "status": status,
                "duration": duration,
                "details": details,
                "errors": errors or [],
            }
        )
        if self.json_mode:
            return
        symbol, colour = STATUS_STYLES[status]
        timing = f" [dim]{duration:.1f}s[/dim]" if duration is not None else ""
        line = f"[{colour}]{symbol}[/{colour}] {escape(name)}{timing}"
        if details and "\n" not in details:
            line += f"  [dim]{escape(details)}[/dim]"
        self.console.print(line)
        if details and "\n" in details:  # several lines: shown indented below
            for detail in details.splitlines():
                self.console.print(f"    [dim]{escape(detail)}[/dim]")
        shown = (errors or [])[:MAX_ERRORS_SHOWN]
        for error in shown:
            location = f"{error['file']}:{error['line']}"
            self.console.print(f"    {escape(location)}  {escape(error['message'])}")
        hidden = len(errors or []) - len(shown)
        if hidden > 0:
            self.console.print(f"    [dim]… and {hidden} more[/dim]")

    def error(self, error: AnkorError) -> None:
        """Show an expected failure with its hint (human mode: on stderr)."""
        self.messages.append({"level": "error", "message": error.message})
        if self.json_mode:
            return
        self.err_console.print(f"[red]✗ {escape(error.message)}[/red]")
        if error.hint:
            self.err_console.print(f"  [dim]→ {escape(error.hint)}[/dim]")

    def finish(self, *, ok: bool, result: dict[str, Any] | None = None) -> None:
        """End the command: in JSON mode, print the whole JSON document.

        ``result`` holds command-specific data (for example the path of a new
        project); it is included in the JSON document under ``"result"``.
        """
        if not self.json_mode:
            return
        document = {
            "ok": ok,
            "steps": self.steps,
            "messages": self.messages,
            "result": result or {},
        }
        # Plain `print` on purpose: Rich would add colours or wrap long lines,
        # which would break the JSON for programs reading it.
        print(json.dumps(document, indent=2, ensure_ascii=False))
