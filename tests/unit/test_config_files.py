"""Tests for reading and validating YAML configuration files."""

from pathlib import Path

import pytest

from ankor.errors import AnkorError
from ankor.models.pack import Pack
from ankor.services.config_files import load_yaml_model, write_yaml_model

VALID_PACK = """\
name: java
description: Java test pack
steps:
  - name: build
    command: ["./mvnw", "compile"]
"""


def test_a_valid_file_is_loaded(tmp_path: Path) -> None:
    path = tmp_path / "pack.yaml"
    path.write_text(VALID_PACK, encoding="utf-8")

    pack = load_yaml_model(path, Pack)

    assert pack.steps[0].command == ["./mvnw", "compile"]


def test_a_missing_file_is_reported(tmp_path: Path) -> None:
    with pytest.raises(AnkorError, match="not found"):
        load_yaml_model(tmp_path / "pack.yaml", Pack)


def test_invalid_yaml_is_reported_with_the_file_name(tmp_path: Path) -> None:
    path = tmp_path / "pack.yaml"
    path.write_text("name: [unclosed", encoding="utf-8")

    with pytest.raises(AnkorError, match="is not valid YAML"):
        load_yaml_model(path, Pack)


def test_validation_errors_name_the_faulty_field(tmp_path: Path) -> None:
    path = tmp_path / "pack.yaml"
    path.write_text(
        VALID_PACK.replace('    command: ["./mvnw", "compile"]\n', ""), encoding="utf-8"
    )

    with pytest.raises(AnkorError) as raised:
        load_yaml_model(path, Pack)

    assert "steps.0.command: Field required" in raised.value.message
    assert raised.value.hint is not None


def test_python_object_tags_are_refused(tmp_path: Path) -> None:
    # With `yaml.load` this tag would run `os.system`; `safe_load` must refuse it.
    path = tmp_path / "pack.yaml"
    path.write_text('name: !!python/object/apply:os.system ["echo pwned"]\n', encoding="utf-8")

    with pytest.raises(AnkorError, match="is not valid YAML"):
        load_yaml_model(path, Pack)


def test_a_written_model_can_be_read_back(tmp_path: Path) -> None:
    path = tmp_path / "pack.yaml"
    path.write_text(VALID_PACK, encoding="utf-8")
    pack = load_yaml_model(path, Pack)

    copy = tmp_path / "copy.yaml"
    write_yaml_model(copy, pack, header="Generated file.\nDo not edit.")

    assert copy.read_text(encoding="utf-8").startswith(
        "# Generated file.\n# Do not edit.\nname: java\n"
    )
    assert load_yaml_model(copy, Pack) == pack
