"""Tests for passing the caller's user and group ids to the container."""

import os
from pathlib import Path

import pytest

import ankor.services.host_user as host_user
from ankor.services.host_user import compose_environment, write_ids_to_env_file


@pytest.fixture
def fake_ids(monkeypatch: pytest.MonkeyPatch) -> None:
    """Pretend the current user has user id 1234 and group id 5678."""
    monkeypatch.setattr(os, "getuid", lambda: 1234, raising=False)
    monkeypatch.setattr(os, "getgid", lambda: 5678, raising=False)


def test_compose_gets_the_callers_ids(fake_ids: None) -> None:
    assert compose_environment() == {"ANKOR_UID": "1234", "ANKOR_GID": "5678"}


def test_a_new_env_file_is_created(tmp_path: Path, fake_ids: None) -> None:
    assert write_ids_to_env_file(tmp_path)

    lines = (tmp_path / ".env").read_text().splitlines()
    assert lines[0].startswith("# Per-machine settings")
    assert lines[1:] == ["ANKOR_UID=1234", "ANKOR_GID=5678"]


def test_other_lines_are_kept_and_old_ids_replaced(tmp_path: Path, fake_ids: None) -> None:
    (tmp_path / ".env").write_text(
        "CLAUDE_CODE_OAUTH_TOKEN=secret\nANKOR_UID=1000\nANKOR_GID=1000\n"
    )

    write_ids_to_env_file(tmp_path)

    assert (tmp_path / ".env").read_text().splitlines() == [
        "CLAUDE_CODE_OAUTH_TOKEN=secret",
        "ANKOR_UID=1234",
        "ANKOR_GID=5678",
    ]


def test_nothing_happens_without_numeric_ids(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # On Windows `os.getuid` does not exist; simulate that.
    monkeypatch.setattr(host_user, "host_ids", lambda: None)

    assert compose_environment() == {}
    assert not write_ids_to_env_file(tmp_path)
    assert not (tmp_path / ".env").exists()
