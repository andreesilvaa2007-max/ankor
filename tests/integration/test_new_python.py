"""Integration tests for ``ankor new --lang python``: the real Python pack and Git.

``uv lock`` (the pack's ``prepare`` command) downloads package metadata, so it is
replaced by a fake that writes a small ``uv.lock``; the end-to-end tests run the
real one.
"""

from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pytest
from click.testing import CliRunner

import ankor.commands.new as new
from ankor.cli import cli
from ankor.services.git import git
from ankor.services.process import CommandResult


def fake_uv_lock(monkeypatch: pytest.MonkeyPatch, ok: bool = True) -> list[list[str]]:
    """Replace the pack's prepare commands; return the commands it was asked to run."""
    calls: list[list[str]] = []

    def run(command: Sequence[str], cwd: Path, **kwargs: Any) -> CommandResult:
        calls.append(list(command))
        if ok:
            (cwd / "uv.lock").write_text("version = 1\n", encoding="utf-8")
        return CommandResult(tuple(command), 0 if ok else 1, "", "" if ok else "no network", 0.0)

    monkeypatch.setattr(new, "run_command", run)
    return calls


def run_new(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, *args: str) -> tuple[int, str]:
    monkeypatch.chdir(tmp_path)
    result = CliRunner().invoke(
        cli, ["new", *args, "--lang", "python", "--no-input", "--no-docker"]
    )
    return result.exit_code, result.output


def test_creates_a_python_project_with_its_lock_in_the_first_commit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    calls = fake_uv_lock(monkeypatch)

    code, output = run_new(tmp_path, monkeypatch, "gestor-de-notas")

    project = tmp_path / "gestor-de-notas"
    assert code == 0, output
    assert calls == [["uv", "lock"]]
    for relative in [
        "pyproject.toml",
        ".python-version",
        "src/gestor_de_notas/__init__.py",  # the module name has no hyphens
        "tests/test_gestor_de_notas.py",
        "Dockerfile",
        "compose.yaml",
        "AGENTS.md",
        ".github/workflows/ci.yml",
    ]:
        assert (project / relative).is_file(), relative
    pyproject = (project / "pyproject.toml").read_text()
    assert 'gestor-de-notas = "gestor_de_notas:main"' in pyproject
    assert "from gestor_de_notas import" in (project / "tests/test_gestor_de_notas.py").read_text()
    committed = git(project, "ls-files").stdout.split()
    assert "uv.lock" in committed  # recorded by the first commit
    assert git(project, "status", "--porcelain").stdout == ""


@pytest.mark.parametrize(
    ("profile", "present", "absent"),
    [
        ("basic", [], ['"mypy', '"bandit']),
        ("recommended", ['"mypy', "[tool.mypy]"], ['"bandit']),
        ("strict", ['"mypy', '"bandit'], []),
    ],
)
def test_dev_tools_follow_the_profile(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    isolated_git: Path,
    profile: str,
    present: list[str],
    absent: list[str],
) -> None:
    fake_uv_lock(monkeypatch)

    code, output = run_new(tmp_path, monkeypatch, "demo", "--analysis-profile", profile)

    assert code == 0, output
    pyproject = (tmp_path / "demo" / "pyproject.toml").read_text()
    for text in present:
        assert text in pyproject
    for text in absent:
        assert text not in pyproject


def test_a_failed_uv_lock_stops_with_the_command_to_retry(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    fake_uv_lock(monkeypatch, ok=False)

    code, output = run_new(tmp_path, monkeypatch, "demo")

    assert code == 1
    assert "uv lock failed" in output and "no network" in output


def test_python_files_do_not_mention_java(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    fake_uv_lock(monkeypatch)

    code, output = run_new(tmp_path, monkeypatch, "demo")

    assert code == 0, output
    for path in (tmp_path / "demo").rglob("*"):
        # docs/adr/ holds the project's own decision records ("ADR-0123" is theirs).
        if path.is_file() and ".git" not in path.parts and "adr" not in path.parts:
            text = path.read_text(encoding="utf-8", errors="ignore").lower()
            for word in ("maven", "mvnw", "pom.xml", "java ", "adr-0"):
                assert word not in text, (path.name, word)
