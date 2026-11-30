"""Tests for running commands in the project container, with the process faked."""

from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pytest

import ankor.services.docker as docker
from ankor.errors import AnkorError
from ankor.services.process import CommandResult


def fake_runner(calls: list[dict[str, Any]], stderr: str = "", code: int = 0) -> Any:
    """A stand-in for ``run_command`` that records how it was called."""

    def run(command: Sequence[str], **kwargs: Any) -> CommandResult:
        calls.append({"command": list(command), **kwargs})
        return CommandResult(tuple(command), code, "", stderr, 0.0)

    return run


def test_commands_run_in_the_app_service_with_the_users_ids(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    calls: list[dict[str, Any]] = []
    monkeypatch.setattr(docker, "run_command", fake_runner(calls))
    monkeypatch.setattr(docker, "compose_environment", lambda: {"ANKOR_UID": "1234"})

    docker.compose_run(tmp_path, ["./mvnw", "test"])

    call = calls[0]
    assert call["command"] == [
        "docker", "compose", "-f", "compose.yaml", "--progress", "quiet", "run", "--rm", "-T",
        "app", "./mvnw", "test",
    ]  # fmt: skip
    assert call["cwd"] == tmp_path
    assert call["env"] == {"ANKOR_UID": "1234"}


def test_interactive_commands_keep_the_terminal(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    calls: list[dict[str, Any]] = []
    monkeypatch.setattr(docker, "run_command", fake_runner(calls))

    docker.compose_run(tmp_path, ["bash"], capture=False, interactive=True)

    assert "-T" not in calls[0]["command"]
    assert calls[0]["capture"] is False


def test_a_stopped_docker_gives_a_hint(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    stderr = "Cannot connect to the Docker daemon at unix:///var/run/docker.sock."
    monkeypatch.setattr(docker, "run_command", fake_runner([], stderr=stderr, code=1))

    with pytest.raises(AnkorError, match="not running") as raised:
        docker.compose_run(tmp_path, ["true"])

    assert raised.value.hint is not None and "systemctl start docker" in raised.value.hint
