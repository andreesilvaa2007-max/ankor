"""End-to-end tests: real Java projects, real Docker, real tools (ADR-0038).

For each analysis profile, one project is generated with ``ankor new`` (which
ends with a first ``ankor check``). Then, for every tool of the profile, a file
with a deliberate mistake is added and ``ankor check --step <step>`` must fail on
that step. This proves both that a new project starts green and that each tool
really catches what it is meant to catch, which unit tests cannot show.

Run with ``ANKOR_E2E=1 uv run pytest -m e2e``. ``ANKOR_E2E_PROFILES`` chooses the
profiles (default: ``recommended``; CI runs all three once a week).
"""

import json
import os
from collections.abc import Iterator
from pathlib import Path

import pytest
from click.testing import CliRunner

from ankor.cli import cli
from ankor.services.process import run_command

pytestmark = pytest.mark.e2e  # every test in this file is an end-to-end test

PROFILES = os.environ.get("ANKOR_E2E_PROFILES", "recommended").split(",")
PACKAGE = "pt.ulisboa.demo"
SOURCE = Path("src/main/java/pt/ulisboa/demo")

# For each tool: the check step that must fail, and a Java file breaking its rule.
BROKEN = {
    "spotless": ("format", "package pt.ulisboa.demo; final class Bad { int x(){return 1;} }\n"),
    "checkstyle": (
        "checkstyle",
        "package pt.ulisboa.demo;\n\n/** Bad. */\nfinal class Bad {\n  private Bad() {}\n\n"
        "  /**\n   * Bad name.\n   *\n   * @return one\n   */\n  static int Bad_Name() {\n"
        "    return 1;\n  }\n}\n",
    ),
    "nullaway": (
        "compile",
        "package pt.ulisboa.demo;\n\nfinal class Bad {\n  static String f() {\n"
        "    return null;\n  }\n}\n",
    ),
    "checker": (
        "compile",
        "package pt.ulisboa.demo;\n\nfinal class Bad {\n  static char f(String s) {\n"
        "    return s.charAt(3);\n  }\n}\n",
    ),
    "spotbugs": (
        "spotbugs",
        "package pt.ulisboa.demo;\n\nfinal class Bad {\n  private int unread;\n\n"
        "  void set(int v) {\n    unread = v;\n  }\n}\n",
    ),
    "liquidjava": (
        "liquidjava",
        "package pt.ulisboa.demo;\n\nimport liquidjava.specification.Refinement;\n\n"
        'final class Bad {\n  static void f() {\n    @Refinement("_ > 0")\n    int a = -1;\n'
        "  }\n}\n",
    ),
}
TOOLS = {
    "basic": ["spotless", "nullaway"],
    "recommended": ["spotless", "nullaway", "checkstyle", "spotbugs"],
    "strict": ["spotless", "nullaway", "checkstyle", "spotbugs", "checker", "liquidjava"],
}


def ankor(project_parent: Path, *args: str) -> tuple[int, str]:
    """Run an ``ankor`` command in-process from ``project_parent``; return code and output."""
    old = Path.cwd()
    os.chdir(project_parent)
    try:
        result = CliRunner().invoke(cli, list(args))
    finally:
        os.chdir(old)
    return result.exit_code, result.output


@pytest.fixture(scope="module", params=PROFILES)
def project(
    request: pytest.FixtureRequest, tmp_path_factory: pytest.TempPathFactory
) -> Iterator[Path]:
    """A project generated once per profile, removed with its Docker image at the end."""
    profile: str = request.param
    parent = tmp_path_factory.mktemp(f"e2e-{profile}")
    # Git must not use the developer's own configuration (see `isolated_git`).
    gitconfig = parent / "gitconfig"
    gitconfig.write_text("[user]\n\tname = E2E\n\temail = e2e@example.com\n", encoding="utf-8")
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("GIT_CONFIG_GLOBAL", str(gitconfig))
        patch.setenv("GIT_CONFIG_NOSYSTEM", "1")
        name = f"demo-{profile}"
        code, output = ankor(
            parent, "new", name, "--no-input", "--package", PACKAGE, "--analysis-profile", profile
        )
        assert code == 0, output  # includes the first `ankor check`
        path = parent / name
        path.joinpath(".profile").write_text(profile, encoding="utf-8")
        yield path
    # Remove the containers, volumes and image this project created.
    run_command(["docker", "compose", "down", "--volumes", "--rmi", "local"], cwd=path)


def check_json(project: Path, *args: str) -> tuple[int, dict[str, object]]:
    """Run ``ankor check --json`` in the project; return the exit code and the document."""
    code, output = ankor(project, "check", "--json", *args)
    return code, json.loads(output)


def test_a_new_project_passes_ankor_check(project: Path) -> None:
    code, document = check_json(project)

    assert code == 0, document
    assert document["ok"] is True


def test_each_tool_catches_its_mistake(project: Path) -> None:
    profile = project.joinpath(".profile").read_text(encoding="utf-8")
    for tool in TOOLS[profile]:
        step, source = BROKEN[tool]
        broken = project / SOURCE / "Bad.java"
        broken.write_text(source, encoding="utf-8")
        try:
            code, document = check_json(project, "--step", step)
        finally:
            broken.unlink()
        steps = document["steps"]
        assert isinstance(steps, list)
        assert code == 1, f"{tool}: {document}"
        assert steps[0]["status"] == "failed", f"{tool} did not fail the {step} step"
