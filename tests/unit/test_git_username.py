"""Tests for guessing the GitHub username, with Git and the GitHub CLI faked."""

from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pytest

import ankor.services.git
from ankor.errors import AnkorError
from ankor.services.git import github_username
from ankor.services.process import CommandResult


def fake_runner(outputs: dict[str, CommandResult | None]) -> Any:
    """A stand-in for ``run_command`` that answers by program name.

    ``None`` means "the program is not installed", like the real function.
    """

    def run(command: Sequence[str], **kwargs: object) -> CommandResult:
        result = outputs[command[0]]
        if result is None:
            raise AnkorError(f"The program '{command[0]}' was not found.")
        return result

    return run


def result(stdout: str, returncode: int = 0) -> CommandResult:
    """A finished command with the given output."""
    return CommandResult(("x",), returncode, stdout, "", 0.0)


@pytest.mark.parametrize(
    "email",
    [
        "123456+andreesilvaa2007-max@users.noreply.github.com",
        "andreesilvaa2007-max@users.noreply.github.com",
    ],
)
def test_the_username_comes_from_a_noreply_email(
    monkeypatch: pytest.MonkeyPatch, email: str
) -> None:
    monkeypatch.setattr(ankor.services.git, "run_command", fake_runner({"git": result(email)}))

    assert github_username(Path()) == "andreesilvaa2007-max"


def test_otherwise_the_github_cli_is_asked(monkeypatch: pytest.MonkeyPatch) -> None:
    runner = fake_runner({"git": result("andre@example.com"), "gh": result("andre-gh\n")})
    monkeypatch.setattr(ankor.services.git, "run_command", runner)

    assert github_username(Path()) == "andre-gh"


@pytest.mark.parametrize("gh", [None, result("", returncode=1)])
def test_no_username_without_noreply_email_or_working_gh(
    monkeypatch: pytest.MonkeyPatch, gh: CommandResult | None
) -> None:
    runner = fake_runner({"git": result("andre@example.com"), "gh": gh})
    monkeypatch.setattr(ankor.services.git, "run_command", runner)

    assert github_username(Path()) is None
