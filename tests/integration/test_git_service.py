"""Integration tests for the Git service, using the real ``git`` program."""

from pathlib import Path

import pytest

from ankor.errors import AnkorError
from ankor.services.git import commit_all, git, init_repository


def test_init_and_first_commit(tmp_path: Path, isolated_git: Path) -> None:
    project = tmp_path / "notas"
    project.mkdir()
    (project / "README.md").write_text("# notas\n", encoding="utf-8")

    init_repository(project)
    commit = commit_all(project, "chore: create project with Ankor 0.1.0")

    assert len(commit) == 40  # a full SHA-1 hash
    assert git(project, "branch", "--show-current").stdout.strip() == "main"
    assert git(project, "log", "--format=%s").stdout.strip() == (
        "chore: create project with Ankor 0.1.0"
    )
    assert git(project, "status", "--porcelain").stdout == ""  # everything committed


def test_missing_identity_gives_a_hint(tmp_path: Path, isolated_git: Path) -> None:
    isolated_git.write_text("", encoding="utf-8")  # no user.name / user.email
    project = tmp_path / "notas"
    project.mkdir()
    (project / "README.md").write_text("# notas\n", encoding="utf-8")
    init_repository(project)

    with pytest.raises(AnkorError) as raised:
        commit_all(project, "chore: create project")

    assert "name and email" in raised.value.message
    assert raised.value.hint is not None and "user.email" in raised.value.hint


def test_git_errors_include_gits_message(tmp_path: Path, isolated_git: Path) -> None:
    with pytest.raises(AnkorError, match="not a git repository"):
        git(tmp_path, "log")
