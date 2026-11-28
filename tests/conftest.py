"""Fixtures shared by every test (pytest loads this file automatically)."""

import os
from pathlib import Path

import pytest

import ankor.commands.new


@pytest.fixture
def isolated_git(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Make Git ignore the developer's own configuration during a test.

    Git reads ``~/.gitconfig`` and ``/etc/gitconfig``; a developer's settings (a
    different default branch, commit signing, hooks…) would change the results.
    ``GIT_CONFIG_GLOBAL`` points Git at an empty file of our own instead, and
    ``GIT_CONFIG_NOSYSTEM`` disables the system file. The fixture writes a test
    identity into that file and returns its path, so a test can remove it.
    """
    config = tmp_path / "gitconfig"
    config.write_text("[user]\n\tname = Test User\n\temail = test@example.com\n", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(config))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    return config


@pytest.fixture(autouse=True)
def no_github_lookup(monkeypatch: pytest.MonkeyPatch) -> None:
    """Stop ``ankor new`` from asking the GitHub CLI for a username during tests.

    ``autouse=True`` applies this fixture to every test without naming it. Tests
    must not depend on the network or on who is logged in to ``gh``, so the lookup
    behaves as if no username were found; tests of the lookup itself replace it.
    """
    monkeypatch.setattr(ankor.commands.new, "github_username", lambda project: None)


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    """Skip the end-to-end tests unless ``ANKOR_E2E=1`` is set.

    pytest calls this function after finding the tests. End-to-end tests build
    Docker images and download Maven dependencies, which takes minutes, so they
    only run when asked for: ``ANKOR_E2E=1 uv run pytest -m e2e``. CI does that in
    its own job (ADR-0038).
    """
    if os.environ.get("ANKOR_E2E") == "1":
        return
    skip = pytest.mark.skip(reason="end-to-end test; set ANKOR_E2E=1 to run it")
    for item in items:
        if "e2e" in item.keywords:
            item.add_marker(skip)
