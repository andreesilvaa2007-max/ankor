"""Tests for ``ankor doctor``, with the programs it runs faked."""

from collections.abc import Sequence
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

import ankor.commands.doctor as doctor
from ankor.errors import AnkorError
from ankor.services.process import CommandResult


def fake_programs(monkeypatch: pytest.MonkeyPatch, answers: dict[str, str | None]) -> None:
    """Pretend each program prints the given first line (None: not installed or failing)."""

    def run(command: Sequence[str], **kwargs: Any) -> CommandResult:
        key = " ".join(command[:2])
        if key not in answers:
            key = command[0]
        answer = answers.get(key, "ok")
        if answer is None and command[0] in ("docker", "gh", "uv", "git") and len(command) == 2:
            raise AnkorError(f"The program '{command[0]}' was not found.")
        code = 0 if answer is not None else 1
        return CommandResult(tuple(command), code, answer or "", "", 0.0)

    monkeypatch.setattr(doctor, "run_command", run)
    # `docker version` runs in the Docker service, which the doctor asks.
    monkeypatch.setattr(doctor.docker, "run_command", run)


def by_name(findings: list[doctor.Finding]) -> dict[str, str]:
    return {finding.name: finding.status for finding in findings}


def test_everything_installed_and_running(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_programs(monkeypatch, {})

    statuses = by_name(doctor.system_checks(needs_github=False))

    assert statuses == {"docker": "ok", "docker compose": "ok", "git": "ok", "uv": "ok", "gh": "ok"}


def test_docker_installed_but_stopped_is_a_failure_with_the_fix(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    fake_programs(monkeypatch, {"docker version": None})

    finding = next(f for f in doctor.system_checks(False) if f.name == "docker")

    assert finding.status == "failed" and "systemctl start docker" in finding.details


def test_missing_gh_is_a_warning_unless_the_project_uses_github(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    fake_programs(monkeypatch, {"gh --version": None, "gh": None})

    assert by_name(doctor.system_checks(needs_github=False))["gh"] == "warning"
    assert by_name(doctor.system_checks(needs_github=True))["gh"] == "failed"


def project(version: str) -> Any:
    """A stand-in for an opened project created by Ankor ``version``."""
    config = SimpleNamespace(
        project=SimpleNamespace(name="Demo"), pack="java", ankor_version=version
    )
    return SimpleNamespace(config=config, path=Path())


def test_a_project_from_another_minor_version_is_a_warning(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_programs(monkeypatch, {})
    monkeypatch.setattr(doctor, "__version__", "0.2.0")

    same = by_name(doctor.project_checks(project("0.2.3")))
    other = by_name(doctor.project_checks(project("0.1.0")))

    assert same["ankor version"] == "ok"
    assert other["ankor version"] == "warning"


def test_the_image_name_is_lower_case(monkeypatch: pytest.MonkeyPatch) -> None:
    seen: list[list[str]] = []

    def run(command: Sequence[str], **kwargs: Any) -> CommandResult:
        seen.append(list(command))
        return CommandResult(tuple(command), 1, "", "", 0.0)

    monkeypatch.setattr(doctor, "run_command", run)

    finding = next(f for f in doctor.project_checks(project("0.1.0")) if f.name == "image")

    assert ["docker", "image", "inspect", "ankor-demo", "--format", "{{.Id}}"] in seen
    assert finding.status == "warning" and "docker compose build" in finding.details


def test_outside_a_project_only_system_and_resources_are_checked(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    import json

    from ankor.options import GlobalOptions

    fake_programs(monkeypatch, {})

    code = doctor.run(GlobalOptions(json_output=True), start=tmp_path)

    names = [step["name"] for step in json.loads(capsys.readouterr().out)["steps"]]
    assert code == 0
    assert "docker" in names and "disk" in names
    assert ".ankor.yaml" not in names and "agent" not in names


def test_a_failure_makes_the_exit_code_1(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    from ankor.options import GlobalOptions

    fake_programs(monkeypatch, {"git --version": None, "git": None})

    assert doctor.run(GlobalOptions(json_output=True), start=tmp_path) == 1


@pytest.mark.parametrize(
    ("url", "shown"),
    [
        ("https://user:ghp_secret@github.com/a/b.git", "https://github.com/a/b.git"),
        ("https://github.com/a/b.git", "https://github.com/a/b.git"),
        ("git@github.com:a/b.git", "git@github.com:a/b.git"),
    ],
)
def test_remote_addresses_are_shown_without_credentials(url: str, shown: str) -> None:
    assert doctor.without_credentials(url) == shown


def test_rootless_docker_and_selinux_are_warnings(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    fake_programs(monkeypatch, {"docker info": '["name=seccomp","name=rootless"]'})
    enforce = tmp_path / "enforce"
    enforce.write_text("1\n", encoding="utf-8")
    monkeypatch.setattr(doctor, "SELINUX_ENFORCE", enforce)

    statuses = by_name(doctor.system_checks(needs_github=False))

    assert statuses["docker mode"] == "warning" and statuses["selinux"] == "warning"


def test_a_normal_docker_has_no_mode_warnings(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    fake_programs(monkeypatch, {"docker info": '["name=seccomp"]'})
    monkeypatch.setattr(doctor, "SELINUX_ENFORCE", tmp_path / "missing")

    statuses = by_name(doctor.system_checks(needs_github=False))

    assert "docker mode" not in statuses and "selinux" not in statuses


def test_a_user_outside_the_docker_group_is_not_told_to_restart_docker(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def run(command: Sequence[str], **kwargs: Any) -> CommandResult:
        if list(command[:2]) == ["docker", "version"]:
            denied = "permission denied while trying to connect to the docker API at unix:///x"
            return CommandResult(tuple(command), 1, "", denied, 0.0)
        return CommandResult(tuple(command), 0, "ok", "", 0.0)

    monkeypatch.setattr(doctor, "run_command", run)
    monkeypatch.setattr(doctor.docker, "run_command", run)

    finding = next(f for f in doctor.system_checks(False) if f.name == "docker")

    assert finding.status == "failed" and "usermod -aG docker" in finding.details
    assert "systemctl" not in finding.details
