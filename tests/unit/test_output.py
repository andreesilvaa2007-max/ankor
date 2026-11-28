"""Tests for the output service (human and JSON modes)."""

import json

import pytest
from rich.console import Console

from ankor.errors import AnkorError
from ankor.options import GlobalOptions
from ankor.services.output import Output


def make_output(options: GlobalOptions) -> tuple[Output, Console, Console]:
    """Create an Output whose consoles record text instead of printing it."""
    # `record=True` keeps everything printed; `export_text()` returns it.
    # A fixed width avoids line wrapping that would depend on the terminal.
    console = Console(record=True, width=120, color_system=None)
    err_console = Console(record=True, width=120, color_system=None)
    return Output(options, console=console, err_console=err_console), console, err_console


def test_human_mode_shows_steps_with_symbols() -> None:
    output, console, _ = make_output(GlobalOptions())

    output.step("tests", "ok", duration=1.25)
    output.step("coverage", "failed", details="72% < 80%")
    output.step("report", "skipped")

    text = console.export_text()
    assert "✓ tests 1.2s" in text  # Rich rounds to one decimal place
    assert "✗ coverage  72% < 80%" in text
    assert "- report" in text


def test_human_mode_prints_errors_and_hints_on_stderr() -> None:
    output, console, err_console = make_output(GlobalOptions())

    output.error(AnkorError("Docker is not running.", hint="Start it."))

    # `export_text()` empties the recording, so read each console only once.
    errors = err_console.export_text()
    assert console.export_text() == ""
    assert "✗ Docker is not running." in errors
    assert "→ Start it." in errors


def test_json_mode_prints_nothing_until_finish(capsys: pytest.CaptureFixture[str]) -> None:
    output, console, err_console = make_output(GlobalOptions(json_output=True))

    output.info("starting")
    output.step("tests", "ok", duration=2.0)
    output.warning("slow")

    # Nothing printed while running…
    assert console.export_text() == ""
    assert err_console.export_text() == ""

    output.finish(ok=True, result={"project": "notas"})

    # …and one valid JSON document at the end.
    document = json.loads(capsys.readouterr().out)
    assert document["ok"] is True
    assert document["steps"] == [
        {"name": "tests", "status": "ok", "duration": 2.0, "details": "", "errors": []}
    ]
    assert {"level": "warning", "message": "slow"} in document["messages"]
    assert document["result"] == {"project": "notas"}


def test_finish_in_human_mode_prints_nothing(capsys: pytest.CaptureFixture[str]) -> None:
    output, _, _ = make_output(GlobalOptions())

    output.finish(ok=True)

    assert capsys.readouterr().out == ""


def test_unknown_step_status_is_a_programming_error() -> None:
    output, _, _ = make_output(GlobalOptions())

    with pytest.raises(ValueError):
        output.step("tests", "passed")


def test_text_with_rich_markup_is_shown_literally() -> None:
    # Square brackets are Rich markup; user-provided text must not be interpreted.
    output, console, _ = make_output(GlobalOptions())

    output.info("[bold]not bold[/bold]")

    assert "[bold]not bold[/bold]" in console.export_text()


def test_failed_steps_list_their_errors() -> None:
    output, console, _ = make_output(GlobalOptions())
    errors = [{"file": f"src/A{i}.java", "line": i, "message": "bad"} for i in range(7)]

    output.step("compile", "failed", errors=errors)

    text = console.export_text()
    assert "src/A0.java:0  bad" in text
    assert "src/A4.java:4  bad" in text
    assert "src/A5.java" not in text  # only the first five are shown
    assert "… and 2 more" in text
