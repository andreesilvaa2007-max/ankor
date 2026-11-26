"""Unit tests for how ``ankor new`` resolves its choices.

These tests use the real Java pack shipped with Ankor (only its ``pack.yaml`` is
read) and replace the prompt functions with fakes, so no terminal is needed.
"""

from collections.abc import Sequence
from datetime import UTC, datetime

import pytest

import ankor.commands.new
from ankor.commands.new import (
    NewRequest,
    class_name,
    default_package,
    resolve_choices,
    template_context,
)
from ankor.errors import AnkorError
from ankor.services import prompts

FIXED_TIME = datetime(2026, 11, 25, 10, 0, tzinfo=UTC)


def test_no_input_uses_the_pack_defaults() -> None:
    loaded, config = resolve_choices(NewRequest(name="notas", no_input=True), now=FIXED_TIME)

    assert loaded.pack.name == "java"
    assert config.project.package == "com.example.notas"
    assert config.license == "none"
    assert config.analysis is not None
    assert config.analysis.profile == "recommended"
    assert config.analysis.tools == ["spotless", "nullaway", "checkstyle", "spotbugs"]
    assert (config.coverage.lines, config.coverage.branches) == (80, 70)
    assert config.created_at == FIXED_TIME


def test_options_win_over_defaults() -> None:
    request = NewRequest(
        name="notas",
        lang="java",
        package="pt.ulisboa.fc.notas",
        license="mit",
        analysis_profile="strict",
        coverage_lines=90,
        coverage_branches=85,
        no_input=True,
    )

    _, config = resolve_choices(request)

    assert config.project.package == "pt.ulisboa.fc.notas"
    assert config.license == "mit"
    assert config.analysis is not None and config.analysis.profile == "strict"
    assert (config.coverage.lines, config.coverage.branches) == (90, 85)


def test_missing_values_are_asked_for(monkeypatch: pytest.MonkeyPatch) -> None:
    questions: list[str] = []

    # Fakes for the three prompt functions: record the question, give an answer.
    def fake_choice(question: str, choices: Sequence[str], default: str) -> str:
        questions.append(question)
        return {"Licence": "apache-2.0", "Analysis profile": "basic"}.get(question, default)

    def fake_text(question: str, default: str) -> str:
        questions.append(question)
        return "pt.ulisboa.notas"

    def fake_percentage(question: str, default: int) -> int:
        questions.append(question)
        return 75

    monkeypatch.setattr(prompts, "ask_choice", fake_choice)
    monkeypatch.setattr(prompts, "ask_text", fake_text)
    monkeypatch.setattr(prompts, "ask_percentage", fake_percentage)

    _, config = resolve_choices(NewRequest(name="notas", lang="java"))

    assert questions == [
        "Package",
        "Licence",
        "Analysis profile",
        "Minimum line coverage (%)",
        "Minimum branch coverage (%)",
    ]
    assert config.project.package == "pt.ulisboa.notas"
    assert config.license == "apache-2.0"
    assert config.analysis is not None and config.analysis.tools == ["spotless", "nullaway"]
    assert config.coverage.lines == 75


def test_individual_tools_make_a_custom_profile_in_pack_order() -> None:
    request = NewRequest(name="notas", analysis_tools=("spotbugs", "spotless"), no_input=True)

    _, config = resolve_choices(request)

    assert config.analysis is not None
    assert config.analysis.profile == "custom"
    assert config.analysis.tools == ["spotless", "spotbugs"]


def test_unknown_tools_are_rejected() -> None:
    with pytest.raises(AnkorError, match="Unknown analysis tools: pmd"):
        resolve_choices(NewRequest(name="notas", analysis_tools=("pmd",), no_input=True))


def test_unknown_profile_is_rejected() -> None:
    with pytest.raises(AnkorError, match="Unknown analysis profile 'paranoid'"):
        resolve_choices(NewRequest(name="notas", analysis_profile="paranoid", no_input=True))


def test_unknown_pack_is_rejected() -> None:
    with pytest.raises(AnkorError, match="Unknown pack 'cobol'"):
        resolve_choices(NewRequest(name="notas", lang="cobol", no_input=True))


@pytest.mark.parametrize("name", ["1notas", "my notas", "notas!", ""])
def test_invalid_names_are_rejected(name: str) -> None:
    with pytest.raises(AnkorError, match="Invalid project name"):
        resolve_choices(NewRequest(name=name, no_input=True))


def test_an_invalid_package_is_rejected() -> None:
    with pytest.raises(AnkorError, match="Invalid project options"):
        resolve_choices(NewRequest(name="notas", package="Pt.Notas", no_input=True))


@pytest.mark.parametrize(
    ("name", "user", "package"),
    [
        ("notas", "andre", "io.github.andre.notas"),
        ("my-App", "Andre-Silva", "io.github.andresilva.myapp"),
        ("a_b", None, "com.example.a_b"),  # no username found
        ("notas", "123abc", "com.example.notas"),  # a segment cannot start with a digit
    ],
)
def test_default_package(name: str, user: str | None, package: str) -> None:
    assert default_package(name, user) == package


def test_the_github_username_is_used_when_found(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(ankor.commands.new, "github_username", lambda project: "andre")

    _, config = resolve_choices(NewRequest(name="notas", no_input=True))

    assert config.project.package == "io.github.andre.notas"


def test_template_context_has_the_package_path() -> None:
    _, config = resolve_choices(NewRequest(name="notas", package="pt.ulisboa.notas", no_input=True))

    context = template_context(config)

    assert context["package_path"] == "pt/ulisboa/notas"
    assert "spotless" in context["tools"]


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("notas", "Notas"),
        ("my-app", "MyApp"),
        ("gestor_de_notas", "GestorDeNotas"),
        ("myAPI", "MyApi"),
        ("p-strict", "Pstrict"),  # no consecutive capitals (Checkstyle naming rule),
    ],
)
def test_class_name_is_pascal_case(name: str, expected: str) -> None:
    assert class_name(name) == expected
