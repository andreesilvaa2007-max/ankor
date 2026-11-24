"""Tests for the command-line entry point.

These tests only check that the terminal input is understood correctly: which
function is called and with which values. The command implementations are
replaced by fakes, so no Docker or other external tool is involved.

Each test follows three blocks separated by a blank line: arrange (prepare),
act (run the CLI) and assert (check the result).
"""

import pytest
from click.testing import CliRunner

from ankor import __version__
from ankor.cli import cli
from ankor.commands import run as run_command
from ankor.options import GlobalOptions


def test_version_option_prints_the_version() -> None:
    # CliRunner runs the CLI inside the test, as if the words were typed in a
    # terminal, and captures the exit code and the printed output.
    result = CliRunner().invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert result.output.strip() == f"ankor, version {__version__}"


def test_help_lists_the_commands() -> None:
    result = CliRunner().invoke(cli, ["--help"])

    assert result.exit_code == 0
    assert "run" in result.output


def test_run_passes_program_arguments_to_the_command(monkeypatch: pytest.MonkeyPatch) -> None:
    # A fake replacement for `commands.run.run` that records how it was called.
    calls: list[tuple[GlobalOptions, tuple[str, ...]]] = []

    def fake_run(options: GlobalOptions, args: tuple[str, ...]) -> int:
        calls.append((options, args))
        return 0

    # `monkeypatch.setattr` swaps the real function for the fake only for the
    # duration of this test; pytest restores the original afterwards.
    monkeypatch.setattr(run_command, "run", fake_run)

    result = CliRunner().invoke(cli, ["run", "--json", "--", "12", "15", "18"])

    assert result.exit_code == 0
    # `--json` became json_output=True and the program arguments arrived untouched.
    assert calls == [(GlobalOptions(json_output=True), ("12", "15", "18"))]


def test_run_returns_the_program_exit_code(monkeypatch: pytest.MonkeyPatch) -> None:
    # A fake that pretends the program failed with exit code 3.
    monkeypatch.setattr(run_command, "run", lambda options, args: 3)

    result = CliRunner().invoke(cli, ["run"])

    # `ankor run` must exit with the same code as the program.
    assert result.exit_code == 3
