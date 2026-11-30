"""Which paths the task agent may not change (ADR-0081)."""

from pathlib import Path

import pytest

from ankor.services.protected_files import is_protected, restore, snapshot


@pytest.mark.parametrize(
    "path",
    [
        "Dockerfile",
        "compose.yaml",
        "compose.override.yaml",  # read by Compose on its own
        "docker-compose.yml",
        ".env",
        ".devcontainer/devcontainer.json",
        ".git/config",
        ".git/hooks/pre-commit",
        "mvnw",
        ".mvn/wrapper/maven-wrapper.properties",
        ".github/workflows/ci.yml",
        ".ankor.yaml",
        ".ankor/prompts/task.md.j2",
        "AGENTS.md",
        ".claude/commands/check.md",
    ],
)
def test_protected(path: str) -> None:
    assert is_protected(path)


@pytest.mark.parametrize(
    "path",
    [
        "pom.xml",  # the agent may add dependencies
        "src/main/java/pt/demo/Demo.java",
        "README.md",
        ".git/objects/ab/cdef",  # read-only in the container anyway
        ".ankor/tasks/20261130-x/attempt-1.log",  # written by Ankor
        ".ankor/agent-settings.json",  # rewritten by Ankor before each attempt
    ],
)
def test_not_protected(path: str) -> None:
    assert not is_protected(path)


def project_with(tmp_path: Path) -> Path:
    """A project with a few protected and unprotected files."""
    (tmp_path / ".devcontainer").mkdir(parents=True)
    (tmp_path / ".devcontainer" / "devcontainer.json").write_text("{}", encoding="utf-8")
    (tmp_path / ".env").write_text("ANKOR_UID=1000\n", encoding="utf-8")
    (tmp_path / "Dockerfile").write_text("FROM good\n", encoding="utf-8")
    (tmp_path / "pom.xml").write_text("<project/>", encoding="utf-8")
    return tmp_path


def test_changed_new_and_deleted_protected_files_are_undone(tmp_path: Path) -> None:
    project = project_with(tmp_path)
    before = snapshot(project)
    (project / "Dockerfile").write_text("FROM evil\n", encoding="utf-8")
    (project / ".env").write_text("ANKOR_MAVEN_CACHE=/\n", encoding="utf-8")  # untracked file
    (project / "compose.override.yaml").write_text("services: {}\n", encoding="utf-8")
    (project / ".devcontainer" / "devcontainer.json").unlink()
    (project / "pom.xml").write_text("<project>changed</project>", encoding="utf-8")

    undone = restore(project, before)

    assert undone == [
        ".devcontainer/devcontainer.json",
        ".env",
        "Dockerfile",
        "compose.override.yaml",
    ]
    assert (project / "Dockerfile").read_text() == "FROM good\n"
    assert (project / ".env").read_text() == "ANKOR_UID=1000\n"
    assert not (project / "compose.override.yaml").exists()
    assert (project / ".devcontainer" / "devcontainer.json").read_text() == "{}"
    assert "changed" in (project / "pom.xml").read_text()  # not protected: kept


def test_a_protected_folder_turned_into_a_link_is_never_written_through(tmp_path: Path) -> None:
    project = project_with(tmp_path / "project")
    outside = tmp_path / "outside"
    outside.mkdir()
    before = snapshot(project)
    for child in (project / ".devcontainer").iterdir():
        child.unlink()
    (project / ".devcontainer").rmdir()
    (project / ".devcontainer").symlink_to(outside, target_is_directory=True)

    restore(project, before)

    assert not (project / ".devcontainer").is_symlink()
    assert (project / ".devcontainer" / "devcontainer.json").read_text() == "{}"
    assert list(outside.iterdir()) == []  # nothing was written outside the project


def test_a_protected_file_replaced_by_a_link_is_restored(tmp_path: Path) -> None:
    project = project_with(tmp_path / "project")
    target = tmp_path / "secret"
    target.write_text("host file", encoding="utf-8")
    before = snapshot(project)
    (project / "Dockerfile").unlink()
    (project / "Dockerfile").symlink_to(target)

    restore(project, before)

    assert not (project / "Dockerfile").is_symlink()
    assert (project / "Dockerfile").read_text() == "FROM good\n"
    assert target.read_text() == "host file"


def test_files_under_a_nested_target_folder_are_still_protected(tmp_path: Path) -> None:
    project = project_with(tmp_path)
    before = snapshot(project)
    (project / ".github" / "target").mkdir(parents=True)
    (project / ".github" / "target" / "evil.yml").write_text("x", encoding="utf-8")

    assert restore(project, before) == [".github/target/evil.yml"]
    assert not (project / ".github" / "target" / "evil.yml").exists()


def test_a_pipe_on_a_protected_path_is_removed_without_reading_it(tmp_path: Path) -> None:
    import os

    project = project_with(tmp_path)
    before = snapshot(project)
    # Reading a pipe with nobody writing to it would block forever.
    os.mkfifo(project / "compose.override.yaml")

    assert restore(project, before) == ["compose.override.yaml"]
    assert not (project / "compose.override.yaml").exists()


def test_a_huge_file_never_stops_the_other_files_being_restored(tmp_path: Path) -> None:
    project = project_with(tmp_path)
    before = snapshot(project)
    (project / ".env").write_text("ANKOR_MAVEN_CACHE=/\n", encoding="utf-8")
    huge = project / "compose.override.yaml"
    with huge.open("wb") as file:
        file.truncate(50 * 1024**3)  # 50 GB, sparse: never read

    undone = restore(project, before)

    assert undone == [".env", "compose.override.yaml"]
    assert (project / ".env").read_text() == "ANKOR_UID=1000\n"  # restored as well
    assert not huge.exists()  # a new oversized file is removed without being read


def test_an_oversized_file_that_cannot_be_put_back_stops_the_task(tmp_path: Path) -> None:
    import pytest as _pytest

    from ankor.errors import AnkorError

    project = project_with(tmp_path)
    big = project / ".github" / "big.bin"
    big.parent.mkdir()
    with big.open("wb") as file:
        file.truncate(2 * 1024 * 1024)  # existed before the attempt: its contents were not kept
    before = snapshot(project)
    (project / ".env").write_text("changed\n", encoding="utf-8")
    with big.open("r+b") as file:
        file.write(b"x")

    with _pytest.raises(AnkorError, match=r"\.github/big\.bin"):
        restore(project, before)
    assert (project / ".env").read_text() == "ANKOR_UID=1000\n"  # still restored first
