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
from ankor.cli import cli, debug_requested, main
from ankor.commands import run as run_command
from ankor.errors import AnkorError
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
    calls: list[tuple[GlobalOptions, run_command.RunRequest]] = []

    def fake_run(options: GlobalOptions, request: run_command.RunRequest) -> int:
        calls.append((options, request))
        return 0

    # `monkeypatch.setattr` swaps the real function for the fake only for the
    # duration of this test; pytest restores the original afterwards.
    monkeypatch.setattr(run_command, "run", fake_run)

    result = CliRunner().invoke(cli, ["run", "--json", "--", "12", "15", "18"])

    assert result.exit_code == 0
    # `--json` became json_output=True and the program arguments arrived untouched.
    options, request = calls[0]
    assert options == GlobalOptions(json_output=True)
    assert request.args == ("12", "15", "18")
    assert request.interactive is False  # CliRunner's input is not a terminal


def test_run_returns_the_program_exit_code(monkeypatch: pytest.MonkeyPatch) -> None:
    # A fake that pretends the program failed with exit code 3.
    monkeypatch.setattr(run_command, "run", lambda options, request: 3)

    result = CliRunner().invoke(cli, ["run"])

    # `ankor run` must exit with the same code as the program.
    assert result.exit_code == 3


def test_expected_errors_become_a_message_and_exit_code_1(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """`main` turns an AnkorError into a short message on stderr and exit code 1."""

    def failing_run(options: GlobalOptions, request: run_command.RunRequest) -> int:
        raise AnkorError("Docker is not running.", hint="Start Docker.")

    monkeypatch.setattr(run_command, "run", failing_run)
    # `main` reads the words from `sys.argv`, like the real executable does.
    monkeypatch.setattr("sys.argv", ["ankor", "run"])

    with pytest.raises(SystemExit) as exited:
        main()

    assert exited.value.code == 1
    errors = capsys.readouterr().err
    assert "Error: Docker is not running." in errors
    assert "→ Start Docker." in errors


@pytest.mark.parametrize(
    ("words", "expected"),
    [
        (["new", "notas", "--debug"], True),
        (["--debug", "run"], True),
        (["new", "notas"], False),
        (["run", "--", "--debug"], False),  # after `--` it belongs to the user's program
    ],
)
def test_debug_requested(words: list[str], expected: bool) -> None:
    assert debug_requested(words) is expected


def test_debug_shows_the_full_error(monkeypatch: pytest.MonkeyPatch) -> None:
    """With --debug, `main` lets the AnkorError propagate (Python prints the traceback)."""

    def failing_run(options: GlobalOptions, request: run_command.RunRequest) -> int:
        raise AnkorError("Docker is not running.")

    monkeypatch.setattr(run_command, "run", failing_run)
    monkeypatch.setattr("sys.argv", ["ankor", "run", "--debug"])

    with pytest.raises(AnkorError, match="Docker is not running"):
        main()


def test_ankor_refuses_to_run_as_root(monkeypatch: pytest.MonkeyPatch) -> None:
    import ankor.cli as cli_module
    from ankor.errors import AnkorError

    monkeypatch.setattr(cli_module, "running_as_root", lambda: True)

    result = CliRunner().invoke(cli_module.cli, ["check"])
    version = CliRunner().invoke(cli_module.cli, ["--version"])

    assert isinstance(result.exception, AnkorError) and "root" in result.exception.message
    assert version.exit_code == 0  # --version still works
