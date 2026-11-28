"""Unit tests for the last steps of ``ankor new`` (hooks, image, first check)."""

from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
from rich.console import Console

import ankor.commands.new as new
from ankor.commands.new import NewRequest, finish_setup
from ankor.errors import AnkorError
from ankor.options import GlobalOptions
from ankor.services.output import Output
from ankor.services.process import CommandResult


def quiet_output() -> Output:
    """An Output that records instead of printing."""
    return Output(
        GlobalOptions(),
        console=Console(record=True, width=120),
        err_console=Console(record=True, width=120),
    )


def statuses(output: Output) -> dict[str, str]:
    return {step["name"]: step["status"] for step in output.steps}


@pytest.fixture
def fakes(monkeypatch: pytest.MonkeyPatch) -> dict[str, Any]:
    """Replace the hooks, the image build and the check; record what was called."""
    calls: dict[str, Any] = {"hooks": 0, "build": 0, "check": 0, "build_code": 0}

    def install_hooks(target: Path) -> None:
        calls["hooks"] += 1

    def compose_build(target: Path) -> CommandResult:
        calls["build"] += 1
        return CommandResult(("docker",), calls["build_code"], "", "boom", 1.0)

    def run_steps(project: Any, steps: Any, output: Output) -> bool:
        calls["check"] += 1
        return True

    monkeypatch.setattr(new, "install_hooks", install_hooks)
    monkeypatch.setattr(new.docker, "compose_build", compose_build)
    # A stand-in for the opened project: only its `pack` and `config` are read.
    monkeypatch.setattr(new, "open_project", lambda target: SimpleNamespace(pack=None, config=None))
    monkeypatch.setattr(new, "select_steps", lambda pack, config, request: [])
    monkeypatch.setattr(new, "in_dependency_order", lambda steps: steps)
    monkeypatch.setattr(new, "run_steps", run_steps)
    return calls


def test_all_steps_run_by_default(fakes: dict[str, Any], tmp_path: Path) -> None:
    output = quiet_output()

    ok = finish_setup(tmp_path, NewRequest(name="notas"), output)

    assert ok
    assert statuses(output) == {"hooks": "ok", "image": "ok"}  # the check adds its own steps
    assert (fakes["hooks"], fakes["build"], fakes["check"]) == (1, 1, 1)


def test_each_step_can_be_turned_off(fakes: dict[str, Any], tmp_path: Path) -> None:
    output = quiet_output()
    request = NewRequest(name="notas", no_git=True, no_docker=True)

    ok = finish_setup(tmp_path, request, output)

    assert ok
    assert statuses(output) == {"hooks": "skipped", "image": "skipped", "check": "skipped"}
    assert (fakes["hooks"], fakes["build"], fakes["check"]) == (0, 0, 0)


def test_a_failed_image_skips_the_check_and_fails(fakes: dict[str, Any], tmp_path: Path) -> None:
    fakes["build_code"] = 1
    output = quiet_output()

    ok = finish_setup(tmp_path, NewRequest(name="notas"), output)

    assert not ok
    assert statuses(output) == {"hooks": "ok", "image": "failed", "check": "skipped"}
    assert fakes["check"] == 0


def test_a_stopped_docker_is_reported_as_a_failed_image(
    fakes: dict[str, Any], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def stopped(target: Path) -> CommandResult:
        raise AnkorError("Docker is installed but not running.", hint="Start it.")

    monkeypatch.setattr(new.docker, "compose_build", stopped)
    output = quiet_output()

    ok = finish_setup(tmp_path, NewRequest(name="notas"), output)

    assert not ok
    image = next(step for step in output.steps if step["name"] == "image")
    assert "not running" in image["details"]


def test_skip_check(fakes: dict[str, Any], tmp_path: Path) -> None:
    output = quiet_output()

    finish_setup(tmp_path, NewRequest(name="notas", skip_check=True), output)

    assert statuses(output)["check"] == "skipped"
    assert fakes["check"] == 0


def test_github_creates_pushes_and_protects(
    fakes: dict[str, Any], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    done: list[str] = []
    monkeypatch.setattr(
        new.github, "create_repository", lambda t, r, public: done.append(f"create {r} {public}")
    )
    monkeypatch.setattr(new.github, "push_main", lambda t: done.append("push"))

    def protect(repo: str) -> bool:
        done.append("protect")
        return True

    monkeypatch.setattr(new.github, "protect_main", protect)
    output = quiet_output()

    ok = finish_setup(tmp_path, NewRequest(name="notas", github=True), output, repo="andre/notas")

    assert ok
    assert done == ["create andre/notas False", "push", "protect"]
    assert statuses(output)["github"] == "ok"
    assert statuses(output)["protection"] == "ok"


def test_unprotected_private_repository_is_a_warning(
    fakes: dict[str, Any], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(new.github, "create_repository", lambda t, r, public: None)
    monkeypatch.setattr(new.github, "push_main", lambda t: None)
    monkeypatch.setattr(new.github, "protect_main", lambda r: False)
    output = quiet_output()

    ok = finish_setup(tmp_path, NewRequest(name="notas", github=True), output, repo="andre/notas")

    assert ok  # the repository exists and the code is pushed
    assert statuses(output)["protection"] == "warning"


def test_without_github_nothing_is_created(fakes: dict[str, Any], tmp_path: Path) -> None:
    output = quiet_output()

    finish_setup(tmp_path, NewRequest(name="notas"), output)

    assert "github" not in statuses(output)
