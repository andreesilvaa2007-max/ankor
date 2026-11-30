"""Unit tests for ``ankor check``, with Docker replaced by a fake.

The fake records each command and answers with a prepared result, so the tests
check the order of the steps, the skipping, the failure pattern and the output
without containers. Running the real steps is the job of the end-to-end tests.
"""

import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pytest

import ankor.commands.check as check
import ankor.commands.common as common
from ankor.commands.check import CheckRequest, extract_errors, summary
from ankor.commands.common import find_project
from ankor.errors import AnkorError
from ankor.options import GlobalOptions
from ankor.services.process import CommandResult

PACK = """\
name: java
description: test pack
analysis:
  tools: [spotless, spotbugs]
  profiles: {basic: [spotless]}
  default_profile: basic
steps:
  - {name: format, command: [fmt], fast: true, tool: spotless}
  - {name: tests, command: [test], needs: [compile]}
  - {name: compile, command: [build]}
  - {name: coverage, command: [cov, "-Dlines={coverage.lines}"], needs: [tests]}
  - {name: spotbugs, command: [bugs], needs: [compile], tool: spotbugs}
  - {name: liquid, command: [lj], fail_if_output_matches: "Refinement Error"}
"""

CONFIG = """\
ankor_version: 0.1.0
created_at: 2026-11-28T10:00:00Z
project: {name: demo, package: pt.demo}
pack: java
analysis: {profile: basic, tools: [spotless]}
coverage: {lines: 85, branches: 70}
"""


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A project folder with .ankor.yaml, using a test pack instead of the real one."""
    packs = tmp_path / "packs"
    (packs / "java" / "template").mkdir(parents=True)
    (packs / "java" / "pack.yaml").write_text(PACK, encoding="utf-8")
    folder = tmp_path / "demo"
    folder.mkdir()
    (folder / ".ankor.yaml").write_text(CONFIG, encoding="utf-8")

    # Load the test pack from `packs`, and no user packs.
    from ankor.services import packs as packs_service

    real_load = packs_service.load_pack
    monkeypatch.setattr(
        common, "load_pack", lambda name: real_load(name, bundled=packs, user=tmp_path / "none")
    )
    return folder


class FakeDocker:
    """Stands in for ``docker.compose_run``: records commands, returns set results."""

    def __init__(self, results: dict[str, tuple[int, str]] | None = None) -> None:
        self.results = results or {}  # first word of the command → (exit code, output)
        self.commands: list[list[str]] = []

    def __call__(self, project: Path, command: Sequence[str], **kwargs: Any) -> CommandResult:
        self.commands.append(list(command))
        code, output = self.results.get(command[0], (0, ""))
        return CommandResult(tuple(command), code, output, "", 0.1)


def run_check(
    project: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    fake: FakeDocker,
    **request: Any,
) -> tuple[int, dict[str, Any]]:
    """Run ``ankor check --json`` with the fake Docker; return the code and the JSON."""
    monkeypatch.setattr(check.docker, "compose_run", fake)
    code = check.run(GlobalOptions(json_output=True), CheckRequest(start=project, **request))
    return code, json.loads(capsys.readouterr().out)


def statuses(document: dict[str, Any]) -> dict[str, str]:
    """Step name → status, from the JSON document."""
    return {step["name"]: step["status"] for step in document["steps"]}


def test_all_enabled_steps_run_in_dependency_order(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake = FakeDocker()

    code, document = run_check(project, monkeypatch, capsys, fake)

    assert code == 0 and document["ok"] is True
    # `compile` runs before `tests` although pack.yaml lists it after; `spotbugs`
    # is left out because the tool is not enabled in .ankor.yaml.
    assert [command[0] for command in fake.commands] == ["fmt", "build", "test", "cov", "lj"]


def test_coverage_threshold_from_ankor_yaml_is_passed(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake = FakeDocker()

    run_check(project, monkeypatch, capsys, fake)

    assert ["cov", "-Dlines=85"] in fake.commands


def test_dependants_of_a_failed_step_are_skipped(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake = FakeDocker({"build": (1, "[ERROR] /workspace/src/A.java:[3,5] cannot find symbol")})

    code, document = run_check(project, monkeypatch, capsys, fake)

    assert code == 1 and document["ok"] is False
    assert statuses(document) == {
        "format": "ok",
        "compile": "failed",
        "tests": "skipped",
        "coverage": "skipped",
        "liquid": "ok",
    }
    compile_step = next(step for step in document["steps"] if step["name"] == "compile")
    assert compile_step["errors"] == [
        {"file": "src/A.java", "line": 3, "message": "cannot find symbol"}
    ]
    assert ["test"] not in fake.commands  # skipped steps are not run


def test_output_matching_the_failure_pattern_fails_the_step(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # LiquidJava's case: an error is printed but the exit code is 0.
    fake = FakeDocker({"lj": (0, "Refinement Error: found `a == -1` but expected `a > 0`")})

    code, document = run_check(project, monkeypatch, capsys, fake)

    assert code == 1
    assert statuses(document)["liquid"] == "failed"


def test_fast_runs_only_fast_steps(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake = FakeDocker()

    code, document = run_check(project, monkeypatch, capsys, fake, fast=True)

    assert code == 0
    assert list(statuses(document)) == ["format"]


def test_step_runs_one_step_without_its_dependencies(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake = FakeDocker()

    code, _ = run_check(project, monkeypatch, capsys, fake, step="tests")

    assert code == 0
    assert fake.commands == [["test"]]


def test_an_unknown_step_lists_the_project_steps(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    code, document = run_check(project, monkeypatch, capsys, FakeDocker(), step="spotbugs")

    assert code == 1
    message = document["messages"][-1]["message"]
    assert "Unknown or disabled step 'spotbugs'" in message


def test_the_project_is_found_from_a_subfolder(project: Path) -> None:
    subfolder = project / "src" / "main"
    subfolder.mkdir(parents=True)

    assert find_project(subfolder) == project.resolve()


def test_outside_a_project_there_is_a_clear_error(tmp_path: Path) -> None:
    with pytest.raises(AnkorError, match="not inside an Ankor project"):
        find_project(tmp_path)


def test_errors_are_read_from_maven_checkstyle_and_liquidjava_output() -> None:
    output = "\n".join(
        [
            "[ERROR] /workspace/src/B.java:[13,5] [NullAway] returning @Nullable expression",
            "[ERROR] /workspace/src/B.java:[13,5] [NullAway] returning @Nullable expression",
            "[WARN] /workspace/src/C.java:12:14: Method name 'Bad_Name' is invalid. [MethodName]",
            "\x1b[1;31mRefinement Error: \x1b[0mfound `a == -1` but expected `a > 0`",
            "12 |     int a = -1;",
            "/workspace/src/D.java:12\x1b[0m",
            "/workspace/src/D.java:11\x1b[0m",
        ]
    )

    assert extract_errors(output) == [
        {"file": "src/B.java", "line": 13, "message": "[NullAway] returning @Nullable expression"},
        {
            "file": "src/C.java",
            "line": 12,
            "message": "Method name 'Bad_Name' is invalid. [MethodName]",
        },
        {
            "file": "src/D.java",
            "line": 12,
            "message": "Refinement Error: found `a == -1` but expected `a > 0`",
        },
    ]


def test_summary_leaves_out_mavens_generic_help() -> None:
    output = "\n".join(
        [
            "[INFO] Building demo",
            "[WARNING] Rule violated for bundle demo: lines covered ratio is 0.75",
            "[ERROR] Failed to execute goal jacoco:check: Coverage checks have not been met.",
            "[ERROR] ",
            "[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.",
            "[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/Mojo",
        ]
    )

    assert summary(output) == (
        "[WARNING] Rule violated for bundle demo: lines covered ratio is 0.75\n"
        "[ERROR] Failed to execute goal jacoco:check: Coverage checks have not been met."
    )


def test_errors_are_read_from_python_tools() -> None:
    output = "\n".join(
        [
            "src/demo/bad.py:1:8: F401 [*] `os` imported but unused",  # ruff
            "src/demo/bad.py:2: error: Incompatible return value type  [return-value]",  # mypy
            "/workspace/src/demo/bad.py:2: B307[bandit]: MEDIUM: Use of eval",  # bandit
            "Found 1 error in 1 file (checked 3 source files)",
        ]
    )

    assert extract_errors(output) == [
        {"file": "src/demo/bad.py", "line": 1, "message": "F401 [*] `os` imported but unused"},
        {
            "file": "src/demo/bad.py",
            "line": 2,
            "message": "error: Incompatible return value type  [return-value]",
        },
        {"file": "src/demo/bad.py", "line": 2, "message": "B307[bandit]: MEDIUM: Use of eval"},
    ]
