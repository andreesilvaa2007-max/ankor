"""Tests for rendering a template folder into a project."""

import os
import stat
from pathlib import Path

import pytest

from ankor.errors import AnkorError
from ankor.services.templates import render_tree


def write(path: Path, text: str) -> Path:
    """Create ``path`` (and its folders) with ``text``."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_j2_files_are_rendered_and_lose_the_suffix(tmp_path: Path) -> None:
    write(tmp_path / "template" / "README.md.j2", "# {{ name }}\n")

    created = render_tree(tmp_path / "template", tmp_path / "out", {"name": "notas"})

    assert created == [Path("README.md")]
    assert (tmp_path / "out" / "README.md").read_text() == "# notas\n"


def test_other_files_are_copied_unchanged(tmp_path: Path) -> None:
    # `{{ }}` in a non-.j2 file must stay as it is (for example GitHub Actions
    # expressions such as `${{ github.ref }}`).
    write(tmp_path / "template" / "ci.yml", "ref: ${{ github.ref }}\n")

    render_tree(tmp_path / "template", tmp_path / "out", {})

    assert (tmp_path / "out" / "ci.yml").read_text() == "ref: ${{ github.ref }}\n"


def test_file_permissions_are_kept(tmp_path: Path) -> None:
    script = write(tmp_path / "template" / "mvnw", "#!/bin/sh\n")
    script.chmod(script.stat().st_mode | stat.S_IXUSR)

    render_tree(tmp_path / "template", tmp_path / "out", {})

    assert os.access(tmp_path / "out" / "mvnw", os.X_OK)


def test_paths_can_contain_template_expressions(tmp_path: Path) -> None:
    write(
        tmp_path / "template" / "src" / "{{ package_path }}" / "Main.java.j2",
        "package {{ package }};\n",
    )

    created = render_tree(
        tmp_path / "template",
        tmp_path / "out",
        {"package": "pt.ulisboa.notas", "package_path": "pt/ulisboa/notas"},
    )

    assert created == [Path("src/pt/ulisboa/notas/Main.java")]
    assert (tmp_path / "out" / created[0]).read_text() == "package pt.ulisboa.notas;\n"


def test_an_undefined_value_is_an_error(tmp_path: Path) -> None:
    write(tmp_path / "template" / "README.md.j2", "{{ missing }}\n")

    with pytest.raises(AnkorError, match=r"README\.md\.j2"):
        render_tree(tmp_path / "template", tmp_path / "out", {})


def test_existing_files_are_never_overwritten(tmp_path: Path) -> None:
    write(tmp_path / "template" / "README.md", "new\n")
    write(tmp_path / "out" / "README.md", "mine\n")

    with pytest.raises(AnkorError, match="overwrite"):
        render_tree(tmp_path / "template", tmp_path / "out", {})
    assert (tmp_path / "out" / "README.md").read_text() == "mine\n"


def test_a_missing_template_folder_is_reported(tmp_path: Path) -> None:
    with pytest.raises(AnkorError, match="no template folder"):
        render_tree(tmp_path / "template", tmp_path / "out", {})


def test_copy_only_files_keep_their_j2_name_and_content(tmp_path: Path) -> None:
    # A template of the generated project: `ankor task` fills it in later.
    write(tmp_path / "template" / ".ankor" / "prompts" / "task.md.j2", "Task: {{ request }}\n")

    created = render_tree(
        tmp_path / "template", tmp_path / "out", {}, copy_only=[".ankor/prompts/*.j2"]
    )

    assert created == [Path(".ankor/prompts/task.md.j2")]
    assert (tmp_path / "out" / created[0]).read_text() == "Task: {{ request }}\n"
