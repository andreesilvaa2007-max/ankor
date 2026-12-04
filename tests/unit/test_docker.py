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


@pytest.mark.parametrize(
    "stderr",
    [
        "unknown shorthand flag: 'f' in -f\n\nUsage:  docker [OPTIONS] COMMAND [ARG...]",
        "docker: unknown command: docker compose",
        "docker: 'compose' is not a docker command.",
    ],
)
def test_a_missing_compose_plugin_gives_the_install_command(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, stderr: str
) -> None:
    # Real output without the Compose plugin: Ubuntu 24.04 with `docker.io` (the first
    # two) and older Docker versions (the last).
    monkeypatch.setattr(docker, "run_command", fake_runner([], stderr=stderr, code=1))

    for call in (
        lambda: docker.compose_run(tmp_path, ["true"]),
        lambda: docker.compose_build(tmp_path),
    ):
        with pytest.raises(AnkorError, match="Docker Compose is not installed") as raised:
            call()
        assert raised.value.hint is not None and "docker-compose-v2" in raised.value.hint


@pytest.mark.parametrize(
    ("stderr", "message", "hint"),
    [
        (
            # Real output of a user outside the docker group (Docker 29).
            "permission denied while trying to connect to the docker API at "
            "unix:///var/run/docker.sock",
            "may not use Docker",
            "usermod -aG docker",
        ),
        (
            # Real output when the daemon cannot see the folder (Docker 29).
            'Error response from daemon: invalid mount config for type "bind": '
            "bind source path does not exist: /tmp/demo",
            "cannot see the project folder",
            "snap",
        ),
    ],
)
def test_docker_setup_problems_are_explained(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, stderr: str, message: str, hint: str
) -> None:
    monkeypatch.setattr(docker, "run_command", fake_runner([], stderr=stderr, code=1))

    with pytest.raises(AnkorError, match=message) as raised:
        docker.compose_run(tmp_path, ["true"])

    assert raised.value.hint is not None and hint in raised.value.hint


def test_older_permission_message_is_explained(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    stderr = (
        "Got permission denied while trying to connect to the Docker daemon socket at "
        "unix:///var/run/docker.sock"
    )
    monkeypatch.setattr(docker, "run_command", fake_runner([], stderr=stderr, code=1))

    with pytest.raises(AnkorError, match="may not use Docker"):
        docker.compose_run(tmp_path, ["true"])


def test_the_containers_own_output_is_not_taken_for_a_docker_error(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # A failing test inside the container that happens to quote Docker's message.
    stderr = "[ERROR] expected: <bind source path does not exist> but was: <ok>"
    monkeypatch.setattr(docker, "run_command", fake_runner([], stderr=stderr, code=1))

    result = docker.compose_run(tmp_path, ["./mvnw", "test"])

    assert not result.ok  # left to the caller, as a failed step


@pytest.mark.parametrize(
    ("stderr", "message"),
    [
        # Compose wraps the daemon's error in its own context.
        (
            "unable to get image 'ankor-demo': Cannot connect to the Docker daemon at "
            "unix:///var/run/docker.sock. Is the docker daemon running?",
            "not running",
        ),
        (
            "unable to get image 'ankor-demo': permission denied while trying to connect "
            "to the Docker daemon socket at unix:///var/run/docker.sock",
            "may not use Docker",
        ),
    ],
)
def test_errors_wrapped_by_compose_are_explained(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, stderr: str, message: str
) -> None:
    monkeypatch.setattr(docker, "run_command", fake_runner([], stderr=stderr, code=1))

    with pytest.raises(AnkorError, match=message):
        docker.compose_run(tmp_path, ["true"])


def test_docker_29_daemon_down_message_is_explained(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # Real output of Docker 29 when the daemon's socket cannot be reached.
    stderr = (
        "failed to connect to the docker API at unix:///var/run/docker.sock; check if the "
        "path is correct and if the daemon is running: dial unix /var/run/docker.sock: "
        "connect: no such file or directory"
    )
    monkeypatch.setattr(docker, "run_command", fake_runner([], stderr=stderr, code=1))

    with pytest.raises(AnkorError, match="not running") as raised:
        docker.compose_run(tmp_path, ["true"])

    assert raised.value.hint is not None and "systemctl start docker" in raised.value.hint


@pytest.mark.parametrize(
    ("code", "stdout", "stderr", "state"),
    [
        (0, "29.1.3\n", "", "running"),
        (
            1,
            "",
            "permission denied while trying to connect to the docker API at unix:///x",
            "no-permission",
        ),
        (
            1,
            "",
            "failed to connect to the docker API at unix:///x; check if the path is correct",
            "down",
        ),
    ],
)
def test_server_status(
    monkeypatch: pytest.MonkeyPatch, code: int, stdout: str, stderr: str, state: str
) -> None:
    def run(command: Sequence[str], **kwargs: Any) -> CommandResult:
        return CommandResult(tuple(command), code, stdout, stderr, 0.0)

    monkeypatch.setattr(docker, "run_command", run)

    assert docker.server_status().state == state


def test_a_huge_line_with_many_separators_is_checked_quickly() -> None:
    import time

    line = "x: " * 200_000  # a container may print anything on a failed step

    started = time.monotonic()
    found = docker.mentions(line, docker.DAEMON_DOWN)

    assert not found and time.monotonic() - started < 1.0
