"""Tests for the GitHub service, with the ``gh`` and ``git`` programs faked.

No test talks to GitHub: the fake answers like ``gh`` would and records the
commands, so the tests check what Ankor asks GitHub to do.
"""

import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pytest

import ankor.services.github as github
from ankor.errors import AnkorError
from ankor.services.process import CommandResult


class FakeRunner:
    """Stands in for ``run_command``: records calls, answers with set results."""

    def __init__(self, answers: dict[str, tuple[int, str, str]] | None = None) -> None:
        self.answers = answers or {}  # key: first two words → (code, stdout, stderr)
        self.calls: list[dict[str, Any]] = []

    def __call__(self, command: Sequence[str], **kwargs: Any) -> CommandResult:
        self.calls.append({"command": list(command), **kwargs})
        if command[0] == "gh-missing":
            raise AnkorError("The program 'gh' was not found.")
        code, out, err = self.answers.get(" ".join(command[:2]), (0, "", ""))
        return CommandResult(tuple(command), code, out, err, 0.0)


@pytest.fixture
def fake(monkeypatch: pytest.MonkeyPatch) -> FakeRunner:
    runner = FakeRunner()
    monkeypatch.setattr(github, "run_command", runner)
    return runner


def test_the_logged_in_user_is_the_owner(fake: FakeRunner) -> None:
    fake.answers["gh api"] = (0, "andre\n", "")

    assert github.logged_in_user() == "andre"


def test_not_logged_in_gives_a_hint(fake: FakeRunner) -> None:
    fake.answers["gh api"] = (1, "", "To get started with GitHub CLI, please run: gh auth login")

    with pytest.raises(AnkorError, match="not logged in") as raised:
        github.logged_in_user()
    assert raised.value.hint is not None and "gh auth login" in raised.value.hint


def test_missing_gh_gives_a_hint(monkeypatch: pytest.MonkeyPatch) -> None:
    def missing(command: Sequence[str], **kwargs: Any) -> CommandResult:
        raise AnkorError("The program 'gh' was not found.")

    monkeypatch.setattr(github, "run_command", missing)

    with pytest.raises(AnkorError, match="not installed"):
        github.logged_in_user()


@pytest.mark.parametrize(("public", "flag"), [(False, "--private"), (True, "--public")])
def test_the_repository_is_private_unless_asked(
    fake: FakeRunner, tmp_path: Path, public: bool, flag: str
) -> None:
    github.create_repository(tmp_path, "andre/notas", public=public)

    assert fake.calls[0]["command"] == [
        "gh", "repo", "create", "andre/notas", flag, "--source", ".", "--remote", "origin",
    ]  # fmt: skip
    assert fake.calls[0]["cwd"] == tmp_path


def test_the_push_skips_the_pre_push_hook(fake: FakeRunner, tmp_path: Path) -> None:
    github.push_main(tmp_path)

    command = fake.calls[0]["command"]
    assert command[:3] == ["git", "-C", str(tmp_path)]
    assert "--no-verify" in command and command[-2:] == ["origin", "main"]


def test_main_requires_pull_requests_and_ci_but_no_approval(fake: FakeRunner) -> None:
    assert github.protect_main("andre/notas") is True

    call = fake.calls[0]
    assert "repos/andre/notas/branches/main/protection" in call["command"]
    rules = json.loads(call["input_text"])
    assert rules["required_status_checks"] == {"strict": True, "contexts": ["check"]}
    assert rules["required_pull_request_reviews"] == {"required_approving_review_count": 0}
    assert rules["allow_force_pushes"] is False and rules["allow_deletions"] is False


def test_a_free_plan_on_a_private_repository_is_only_reported(fake: FakeRunner) -> None:
    message = (
        '{"message":"Upgrade to GitHub Pro or make this repository public to enable this feature."}'
    )
    fake.answers["gh api"] = (1, message, "")

    assert github.protect_main("andre/notas") is False
