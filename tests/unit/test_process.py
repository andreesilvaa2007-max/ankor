"""Tests for running external programs.

These tests run the current Python interpreter (`sys.executable`) as the external
program: it exists on every machine that runs the tests and its behaviour is fully
controlled by the `-c` code, so the tests need no Docker or Git.
"""

import logging
import sys

import pytest

from ankor.errors import AnkorError
from ankor.services.process import run_command


def test_successful_command_captures_output() -> None:
    result = run_command([sys.executable, "-c", "print('hello')"])

    assert result.ok
    assert result.returncode == 0
    assert result.stdout.strip() == "hello"
    assert result.duration >= 0


def test_failing_command_reports_the_exit_code_without_raising() -> None:
    result = run_command([sys.executable, "-c", "import sys; sys.exit(3)"])

    assert not result.ok
    assert result.returncode == 3


def test_missing_program_raises_a_friendly_error() -> None:
    with pytest.raises(AnkorError) as raised:
        run_command(["ankor-program-that-does-not-exist"])

    assert "was not found" in raised.value.message
    assert raised.value.hint is not None


def test_extra_environment_variables_reach_the_command() -> None:
    code = "import os; print(os.environ['ANKOR_TEST_VALUE'])"
    result = run_command([sys.executable, "-c", code], env={"ANKOR_TEST_VALUE": "42"})

    assert result.stdout.strip() == "42"


def test_command_and_output_are_logged(caplog: pytest.LogCaptureFixture) -> None:
    # `caplog` (from pytest) records the log messages emitted during the test.
    with caplog.at_level(logging.DEBUG, logger="ankor"):
        run_command([sys.executable, "-c", "print('logged')"])

    assert any("$ " in record.getMessage() for record in caplog.records)
    assert any("logged" in record.getMessage() for record in caplog.records)
