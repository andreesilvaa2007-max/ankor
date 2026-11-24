"""Tests for logging configuration."""

import logging
from pathlib import Path

import pytest

from ankor.options import GlobalOptions
from ankor.services.logs import configure_logging, prune_old_logs, terminal_level


def test_default_terminal_level_is_warning(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("ANKOR_LOG_LEVEL", raising=False)

    assert terminal_level(GlobalOptions()) == logging.WARNING


def test_verbose_shows_debug(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("ANKOR_LOG_LEVEL", raising=False)

    assert terminal_level(GlobalOptions(verbose=True)) == logging.DEBUG


def test_environment_variable_overrides_the_level(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ANKOR_LOG_LEVEL", "info")

    assert terminal_level(GlobalOptions(verbose=True)) == logging.INFO


def test_invalid_environment_level_is_ignored(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ANKOR_LOG_LEVEL", "LOUD")

    assert terminal_level(GlobalOptions()) == logging.WARNING


def test_log_file_records_debug_messages(tmp_path: Path) -> None:
    # `tmp_path` (from pytest) is a fresh temporary folder for this test only.
    log_file = configure_logging(GlobalOptions(), log_dir=tmp_path / "logs", command="check")
    logging.getLogger("ankor.test").debug("detail for later")
    for handler in logging.getLogger("ankor").handlers:
        handler.flush()

    assert log_file is not None
    assert log_file.name.endswith("-check.log")
    assert "detail for later" in log_file.read_text(encoding="utf-8")


def test_without_a_log_dir_no_file_is_created() -> None:
    assert configure_logging(GlobalOptions(), log_dir=None, command="new") is None


def test_only_the_most_recent_logs_are_kept(tmp_path: Path) -> None:
    for index in range(25):
        (tmp_path / f"2026112{index:02d}-check.log").write_text("x")

    prune_old_logs(tmp_path, keep=20)

    remaining = sorted(path.name for path in tmp_path.glob("*.log"))
    assert len(remaining) == 20
    assert remaining[0] == "202611205-check.log"  # the five oldest were deleted
