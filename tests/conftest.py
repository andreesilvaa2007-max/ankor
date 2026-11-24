"""Fixtures shared by every test (pytest loads this file automatically)."""

from pathlib import Path

import pytest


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
