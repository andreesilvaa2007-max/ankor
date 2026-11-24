"""Tests for finding and loading language packs.

Each test builds its own pack folders inside `tmp_path`, so the tests do not depend
on the packs shipped with Ankor.
"""

import logging
from pathlib import Path

import pytest

from ankor.errors import AnkorError
from ankor.services.packs import discover_packs, load_pack, user_packs_dir


def make_pack(root: Path, name: str, *, yaml_name: str | None = None) -> Path:
    """Create a minimal pack folder called ``name`` under ``root``."""
    folder = root / name
    (folder / "template").mkdir(parents=True)
    (folder / "pack.yaml").write_text(
        f"name: {yaml_name or name}\n"
        "description: test pack\n"
        "steps:\n"
        "  - {name: build, command: [make]}\n",
        encoding="utf-8",
    )
    return folder


def test_bundled_and_user_packs_are_found(tmp_path: Path) -> None:
    make_pack(tmp_path / "bundled", "java")
    make_pack(tmp_path / "user", "go")

    found = discover_packs(tmp_path / "bundled", tmp_path / "user")

    assert {name: location.origin for name, location in found.items()} == {
        "java": "bundled",
        "go": "user",
    }


def test_folders_without_pack_yaml_are_ignored(tmp_path: Path) -> None:
    (tmp_path / "bundled" / "notes").mkdir(parents=True)

    assert discover_packs(tmp_path / "bundled", tmp_path / "user") == {}


def test_a_user_pack_cannot_replace_a_bundled_one(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    make_pack(tmp_path / "bundled", "java")
    make_pack(tmp_path / "user", "java")

    with caplog.at_level(logging.WARNING, logger="ankor"):
        found = discover_packs(tmp_path / "bundled", tmp_path / "user")

    assert found["java"].origin == "bundled"
    assert "Ignoring user pack 'java'" in caplog.text


def test_load_pack_returns_the_validated_pack(tmp_path: Path) -> None:
    make_pack(tmp_path / "bundled", "java")

    loaded = load_pack("java", bundled=tmp_path / "bundled", user=tmp_path / "user")

    assert loaded.pack.name == "java"
    assert loaded.template_dir == tmp_path / "bundled" / "java" / "template"


def test_an_unknown_pack_lists_the_available_ones(tmp_path: Path) -> None:
    make_pack(tmp_path / "bundled", "java")

    with pytest.raises(AnkorError) as raised:
        load_pack("rust", bundled=tmp_path / "bundled", user=tmp_path / "user")

    assert raised.value.message == "Unknown pack 'rust'."
    assert raised.value.hint == "Available packs: java."


def test_the_folder_and_yaml_names_must_match(tmp_path: Path) -> None:
    make_pack(tmp_path / "bundled", "java", yaml_name="kotlin")

    with pytest.raises(AnkorError, match="called 'kotlin'"):
        load_pack("java", bundled=tmp_path / "bundled", user=tmp_path / "user")


def test_user_packs_follow_xdg_config_home(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))

    assert user_packs_dir() == tmp_path / "ankor" / "packs"
