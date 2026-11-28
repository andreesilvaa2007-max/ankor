"""Unit tests for ``ankor run`` and ``ankor shell``, with Docker replaced by a fake."""

import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pytest

import ankor.commands.common as common
import ankor.commands.run as run_command
import ankor.commands.shell as shell_command
from ankor.options import GlobalOptions
from ankor.services.process import CommandResult

PACK = """\
name: java
description: test pack
run:
  build: [build, "{project.name}"]
  command: [java, -jar, "target/{project.name}-dev.jar"]
steps:
  - {name: compile, command: [build]}
"""

CONFIG = """\
ankor_version: 0.1.0
created_at: 2026-11-28T10:00:00Z
project: {name: notas, package: pt.notas}
pack: java
"""


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A project folder with .ankor.yaml, using a test pack instead of the real one."""
    packs = tmp_path / "packs"
    (packs / "java" / "template").mkdir(parents=True)
    (packs / "java" / "pack.yaml").write_text(PACK, encoding="utf-8")
    folder = tmp_path / "notas"
    folder.mkdir()
    (folder / ".ankor.yaml").write_text(CONFIG, encoding="utf-8")
    from ankor.services import packs as packs_service

    real_load = packs_service.load_pack
    monkeypatch.setattr(
        common, "load_pack", lambda name: real_load(name, bundled=packs, user=tmp_path / "none")
    )
    return folder


class FakeDocker:
    """Records each call to ``compose_run`` and answers with set exit codes."""

    def __init__(self, codes: dict[str, int] | None = None) -> None:
        self.codes = codes or {}
        self.calls: list[dict[str, Any]] = []

    def __call__(self, project: Path, command: Sequence[str], **kwargs: Any) -> CommandResult:
        self.calls.append({"command": list(command), **kwargs})
        code = self.codes.get(command[0], 0)
        return CommandResult(tuple(command), code, "", "", 0.1)


def test_run_builds_then_runs_with_the_arguments(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake = FakeDocker()
    monkeypatch.setattr(run_command.docker, "compose_run", fake)
    request = run_command.RunRequest(args=("12", "15"), interactive=False, start=project)

    code = run_command.run(GlobalOptions(json_output=True), request)

    assert code == 0
    assert fake.calls[0]["command"] == ["build", "notas"]  # placeholders filled in
    assert fake.calls[1]["command"] == ["java", "-jar", "target/notas-dev.jar", "12", "15"]
    assert fake.calls[1]["capture"] is False  # the program prints to the terminal
    assert fake.calls[1]["interactive"] is False
    assert json.loads(capsys.readouterr().out)["result"] == {"exit_code": 0}


def test_run_returns_the_programs_exit_code(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(run_command.docker, "compose_run", FakeDocker({"java": 3}))

    code = run_command.run(GlobalOptions(json_output=True), run_command.RunRequest(start=project))

    assert code == 3


def test_a_failed_build_does_not_start_the_program(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake = FakeDocker({"build": 1})
    monkeypatch.setattr(run_command.docker, "compose_run", fake)

    code = run_command.run(GlobalOptions(json_output=True), run_command.RunRequest(start=project))

    assert code == 1
    assert len(fake.calls) == 1  # only the build ran
    assert json.loads(capsys.readouterr().out)["steps"][0]["status"] == "failed"


def test_shell_opens_bash_with_the_keyboard_attached(
    project: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    fake = FakeDocker()
    monkeypatch.setattr(shell_command.docker, "compose_run", fake)

    code = shell_command.run(GlobalOptions(), start=project)

    assert code == 0
    assert fake.calls == [{"command": ["bash"], "capture": False, "interactive": True}]


def test_shell_outside_a_project_fails_clearly(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    code = shell_command.run(GlobalOptions(), start=tmp_path)

    assert code == 1
    assert "not inside an Ankor project" in capsys.readouterr().err
