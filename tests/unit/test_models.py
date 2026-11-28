"""Tests for the configuration models (``pack.yaml`` and ``.ankor.yaml``)."""

from typing import Any

import pytest
from pydantic import ValidationError

from ankor.models.pack import Pack
from ankor.models.project_config import ProjectConfig


def valid_pack() -> dict[str, Any]:
    """A small but complete pack definition, as plain data (like parsed YAML)."""
    return {
        "name": "java",
        "description": "Java test pack",
        "run": {"build": ["./mvnw", "package"], "command": ["java", "-jar", "app.jar"]},
        "analysis": {
            "tools": ["spotless", "nullaway"],
            "profiles": {"basic": ["spotless"], "recommended": ["spotless", "nullaway"]},
            "default_profile": "recommended",
        },
        "steps": [
            {
                "name": "format",
                "command": ["./mvnw", "spotless:check"],
                "fast": True,
                "tool": "spotless",
            },
            {"name": "build", "command": ["./mvnw", "compile"]},
            {"name": "tests", "command": ["./mvnw", "test"], "needs": ["build"]},
        ],
    }


def test_a_valid_pack_is_accepted_with_defaults() -> None:
    pack = Pack.model_validate(valid_pack())

    assert pack.name == "java"
    assert [step.name for step in pack.steps] == ["format", "build", "tests"]
    assert pack.coverage.lines == 80  # default threshold
    assert pack.steps[1].fast is False  # default


def test_unknown_keys_are_rejected() -> None:
    data = valid_pack()
    data["steps"][0]["comand"] = ["typo"]

    with pytest.raises(ValidationError, match="comand"):
        Pack.model_validate(data)


def test_a_step_cannot_need_a_missing_step() -> None:
    data = valid_pack()
    data["steps"][2]["needs"] = ["compile"]

    with pytest.raises(ValidationError, match="needs unknown steps: compile"):
        Pack.model_validate(data)


def test_cyclic_step_dependencies_are_rejected() -> None:
    data = valid_pack()
    data["steps"][1]["needs"] = ["tests"]  # build needs tests, tests needs build

    with pytest.raises(ValidationError, match="cycle"):
        Pack.model_validate(data)


def test_duplicate_step_names_are_rejected() -> None:
    data = valid_pack()
    data["steps"][2]["name"] = "build"

    with pytest.raises(ValidationError, match="duplicate step names: build"):
        Pack.model_validate(data)


def test_profiles_may_only_use_offered_tools() -> None:
    data = valid_pack()
    data["analysis"]["profiles"]["strict"] = ["spotless", "checker"]

    with pytest.raises(ValidationError, match="unknown tools: checker"):
        Pack.model_validate(data)


def test_the_default_profile_must_exist() -> None:
    data = valid_pack()
    data["analysis"]["default_profile"] = "strict"

    with pytest.raises(ValidationError, match="default_profile 'strict'"):
        Pack.model_validate(data)


def test_a_step_tool_must_be_an_offered_tool() -> None:
    data = valid_pack()
    data["steps"][0]["tool"] = "checkstyle"

    with pytest.raises(ValidationError, match="unknown tool 'checkstyle'"):
        Pack.model_validate(data)


def test_coverage_thresholds_must_be_percentages() -> None:
    data = valid_pack()
    data["coverage"] = {"lines": 120}

    with pytest.raises(ValidationError, match="less than or equal to 100"):
        Pack.model_validate(data)


def valid_project() -> dict[str, Any]:
    """A minimal `.ankor.yaml`, as plain data."""
    return {
        "ankor_version": "0.1.0",
        "created_at": "2026-11-25T10:00:00Z",
        "project": {"name": "notas", "package": "pt.ulisboa.fc.notas"},
        "pack": "java",
    }


def test_a_minimal_project_config_gets_defaults() -> None:
    config = ProjectConfig.model_validate(valid_project())

    assert config.license == "none"
    assert config.agent.max_attempts == 3
    assert config.agent.limits.attempt_timeout_minutes == 10
    assert config.github.enabled is False


def test_an_unknown_license_is_rejected() -> None:
    data = valid_project()
    data["license"] = "proprietary"

    with pytest.raises(ValidationError, match="license"):
        ProjectConfig.model_validate(data)


def test_an_invalid_java_package_is_rejected() -> None:
    data = valid_project()
    data["project"]["package"] = "Pt.Ulisboa"

    with pytest.raises(ValidationError, match=r"project\.package|package"):
        ProjectConfig.model_validate(data)


def test_a_failure_pattern_must_be_a_valid_regular_expression() -> None:
    data = valid_pack()
    data["steps"][0]["fail_if_output_matches"] = "Refinement (Error"

    with pytest.raises(ValidationError, match="not a valid regular expression"):
        Pack.model_validate(data)


def test_the_java_pack_detects_liquidjava_errors_by_their_text() -> None:
    # LiquidJava exits with code 0 even when it finds errors (see pack.yaml).
    import re

    from ankor.services.packs import load_pack

    step = next(s for s in load_pack("java").pack.steps if s.name == "liquidjava")
    assert step.fail_if_output_matches is not None
    pattern = re.compile(step.fail_if_output_matches)
    assert pattern.search("Refinement Error: found `a == -1` but expected `a > 0`")
    assert pattern.search("State Refinement Error: found connection(socket) == bound")
    assert not pattern.search("[INFO] BUILD SUCCESS")
