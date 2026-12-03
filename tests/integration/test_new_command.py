"""Integration tests for ``ankor new``: the real Java pack, real files, real Git."""

import json
import os
import xml.dom.minidom
from pathlib import Path

import pytest
from click.testing import CliRunner

from ankor.cli import cli
from ankor.commands.new import CLAUDE_CODE_VERSION
from ankor.models.project_config import ProjectConfig
from ankor.services.config_files import load_yaml_model
from ankor.services.git import git


def run_new(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, *args: str) -> tuple[int, str]:
    """Run ``ankor new --no-docker`` inside ``tmp_path``; return the exit code and output.

    ``--no-docker`` skips building the image and the first check, which take
    minutes and are covered by the end-to-end tests.
    """
    monkeypatch.chdir(tmp_path)  # the project is created in the current folder
    result = CliRunner().invoke(cli, ["new", *args, "--no-docker"])
    return result.exit_code, result.output


def test_creates_a_java_project_with_a_first_commit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    code, output = run_new(
        tmp_path, monkeypatch, "notas", "--no-input", "--package", "pt.ulisboa.notas"
    )

    project = tmp_path / "notas"
    assert code == 0, output
    assert "✓ files" in output
    assert "✓ git" in output
    for relative in [
        ".ankor.yaml",
        ".gitignore",
        "README.md",
        "pom.xml",
        "src/main/java/pt/ulisboa/notas/Notas.java",
        "src/test/java/pt/ulisboa/notas/NotasTest.java",
    ]:
        assert (project / relative).is_file(), relative

    # Templates were rendered with the chosen values.
    main_class = (project / "src/main/java/pt/ulisboa/notas/Notas.java").read_text()
    assert "package pt.ulisboa.notas;" in main_class
    assert "public final class Notas {" in main_class
    assert "Replace it" in main_class  # the class says it is only a starting point
    assert "<mainClass>pt.ulisboa.notas.Notas</mainClass>" in (project / "pom.xml").read_text()
    assert "<artifactId>notas</artifactId>" in (project / "pom.xml").read_text()

    # `.ankor.yaml` is valid and records the choices.
    config = load_yaml_model(project / ".ankor.yaml", ProjectConfig)
    assert config.project.package == "pt.ulisboa.notas"

    # Everything is committed on main, except `.env`, which Git ignores.
    assert git(project, "status", "--porcelain").stdout == ""
    assert f"ANKOR_UID={os.getuid()}" in (project / ".env").read_text()
    assert ".env" not in git(project, "ls-files").stdout.split()
    assert git(project, "log", "--format=%s").stdout.startswith("chore: create notas with Ankor")


def test_no_git_creates_only_the_files(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    code, output = run_new(tmp_path, monkeypatch, "notas", "--no-input", "--no-git")

    assert code == 0, output
    assert "- git  --no-git" in output
    assert not (tmp_path / "notas" / ".git").exists()


def test_json_output_is_one_document(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    code, output = run_new(tmp_path, monkeypatch, "notas", "--no-input", "--json")

    document = json.loads(output)
    assert code == 0
    assert document["ok"] is True
    assert [step["name"] for step in document["steps"]] == [
        "files",
        "user ids",
        "git",
        "hooks",
        "image",
        "check",
    ]
    statuses = {step["name"]: step["status"] for step in document["steps"]}
    assert statuses["image"] == statuses["check"] == "skipped"  # --no-docker
    assert document["result"]["pack"] == "java"


def test_an_existing_non_empty_folder_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    (tmp_path / "notas").mkdir()
    (tmp_path / "notas" / "mine.txt").write_text("keep me", encoding="utf-8")

    code, output = run_new(tmp_path, monkeypatch, "notas", "--no-input")

    assert code == 1
    assert "already exists" in output
    assert (tmp_path / "notas" / "mine.txt").read_text() == "keep me"


def test_out_of_range_coverage_is_rejected_by_the_cli(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    code, output = run_new(tmp_path, monkeypatch, "notas", "--coverage-lines", "120")

    assert code == 2  # Click's exit code for invalid usage
    assert "120" in output


def test_the_container_environment_is_generated(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    code, output = run_new(tmp_path, monkeypatch, "Notas", "--no-input", "--no-git")

    project = tmp_path / "Notas"
    assert code == 0, output
    # The Maven Wrapper script must stay executable after being copied.
    assert os.access(project / "mvnw", os.X_OK)
    assert "apache-maven-3.10.2" in (project / ".mvn/wrapper/maven-wrapper.properties").read_text()
    dockerfile = (project / "Dockerfile").read_text()
    assert dockerfile.startswith("# Image of the Notas development environment")
    assert f"ARG CLAUDE_CODE_VERSION={CLAUDE_CODE_VERSION}" in dockerfile
    # Docker image names must be lower case.
    assert "image: ankor-notas" in (project / "compose.yaml").read_text()
    assert '"name": "Notas"' in (project / ".devcontainer/devcontainer.json").read_text()


def test_a_chosen_licence_is_written(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    code, output = run_new(tmp_path, monkeypatch, "notas", "--no-input", "--license", "mit")

    project = tmp_path / "notas"
    assert code == 0, output
    licence = (project / "LICENSE").read_text(encoding="utf-8")
    assert licence.startswith("MIT License")
    assert "Test User" in licence  # the name from the test's Git configuration
    assert "<name>MIT License</name>" in (project / "pom.xml").read_text()
    assert "MIT" in (project / "README.md").read_text()


def test_no_licence_means_no_licence_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    code, output = run_new(tmp_path, monkeypatch, "notas", "--no-input")

    assert code == 0, output
    assert not (tmp_path / "notas" / "LICENSE").exists()
    assert "<licenses>" not in (tmp_path / "notas" / "pom.xml").read_text()


def test_generated_files_do_not_mention_ankor_internals(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    """Generated files are read by the project's users, who do not have Ankor's ADRs.

    They explain themselves and may link to Ankor's documentation, but must not
    refer to internal decision numbers such as "ADR-0020".
    """
    code, output = run_new(tmp_path, monkeypatch, "notas", "--no-input", "--license", "mit")

    assert code == 0, output
    project = tmp_path / "notas"
    for path in project.rglob("*"):
        # docs/adr/ holds the project's own decision records, where numbers such
        # as "ADR-0123" refer to the project's ADRs, not to Ankor's.
        if path.is_file() and ".git" not in path.parts and "adr" not in path.parts:
            text = path.read_text(encoding="utf-8", errors="ignore")
            assert "ADR-0" not in text, path.relative_to(project)


# Maven artifact that each analysis tool adds to pom.xml.
TOOL_ARTIFACTS = {
    "spotless": "spotless-maven-plugin",
    "nullaway": "nullaway",
    "checkstyle": "maven-checkstyle-plugin",
    "spotbugs": "spotbugs-maven-plugin",
    "checker": "<artifactId>checker</artifactId>",
    "liquidjava": "liquidjava-verifier",
}


@pytest.mark.parametrize(
    ("profile", "tools"),
    [
        ("basic", {"spotless", "nullaway"}),
        ("recommended", {"spotless", "nullaway", "checkstyle", "spotbugs"}),
        ("strict", set(TOOL_ARTIFACTS)),
    ],
)
def test_pom_contains_only_the_tools_of_the_profile(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    isolated_git: Path,
    profile: str,
    tools: set[str],
) -> None:
    code, output = run_new(
        tmp_path, monkeypatch, "notas", "--no-input", "--no-git", "--analysis-profile", profile
    )

    assert code == 0, output
    pom = (tmp_path / "notas" / "pom.xml").read_text()
    for tool, artifact in TOOL_ARTIFACTS.items():
        assert (artifact in pom) == (tool in tools), f"{tool} in the {profile} profile"
    # The pom must be well-formed XML whatever the combination of tools.
    # Security note (ruff S318): the XML is the file Ankor itself just generated.
    xml.dom.minidom.parseString(pom)  # noqa: S318


def test_agent_and_decision_files_are_generated(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    code, output = run_new(
        tmp_path, monkeypatch, "notas", "--no-input", "--no-git", "--analysis-profile", "basic"
    )

    project = tmp_path / "notas"
    assert code == 0, output
    assert "read" in output and "AGENTS.md" in output  # the agent is told where to look
    assert (project / "CLAUDE.md").read_text() == "@AGENTS.md\n"
    for relative in [
        ".claude/commands/check.md",
        ".claude/commands/task.md",
        ".claude/skills/ankor/SKILL.md",
        "docs/adr/template.md",
        "docs/adr/0001-use-markdown-architectural-decision-records.md",
    ]:
        assert (project / relative).is_file(), relative

    # AGENTS.md describes only the tools of the chosen profile.
    agents = (project / "AGENTS.md").read_text()
    assert "NullAway" in agents and "SpotBugs" not in agents
    assert "80% of lines" in agents
    assert "Notas.java" in agents  # points at the starting point to replace
    # Agents in the container get the check commands, since `ankor` is not there.
    assert "- compile: `./mvnw --quiet compile`" in agents

    # The prompt is a template of the project itself: copied, not rendered.
    prompt = project / ".ankor/prompts/task.md.j2"
    assert "{{ request }}" in prompt.read_text()


def test_github_files_are_generated_unchanged(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    """CI, release, Dependabot and the PR and issue templates are copied as they are.

    The workflows contain GitHub Actions expressions such as `${{ github.ref }}`,
    which must reach the project untouched (they are not Jinja2 templates).
    """
    code, output = run_new(tmp_path, monkeypatch, "notas", "--no-input", "--no-git")

    project = tmp_path / "notas"
    assert code == 0, output
    for relative in [
        ".github/workflows/ci.yml",
        ".github/workflows/release.yml",
        ".github/dependabot.yml",
        ".github/pull_request_template.md",
        ".github/ISSUE_TEMPLATE/bug_report.yml",
        ".github/ISSUE_TEMPLATE/feature_request.yml",
        "cliff.toml",
    ]:
        assert (project / relative).is_file(), relative
    assert "ci-${{ github.ref }}" in (project / ".github/workflows/ci.yml").read_text()
    assert "ankor check" in (project / ".github/workflows/ci.yml").read_text()


def test_the_git_hooks_are_installed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    code, output = run_new(tmp_path, monkeypatch, "notas", "--no-input")

    hooks = tmp_path / "notas" / ".git" / "hooks"
    assert code == 0, output
    assert "✓ hooks" in output
    for hook in ["pre-commit", "commit-msg", "pre-push"]:
        assert "pre-commit" in (hooks / hook).read_text(), hook  # written by pre-commit


def test_github_records_the_repository_before_the_first_commit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    import ankor.commands.new as new_module

    # Pretend to be logged in as "andre" and keep GitHub itself out of the test.
    monkeypatch.setattr(new_module.github, "logged_in_user", lambda: "andre")
    monkeypatch.setattr(new_module, "publish_on_github", lambda target, repo, public, output: True)

    code, output = run_new(tmp_path, monkeypatch, "notas", "--no-input", "--github")

    assert code == 0, output
    config = load_yaml_model(tmp_path / "notas" / ".ankor.yaml", ProjectConfig)
    assert config.github.enabled is True and config.github.repo == "andre/notas"
    assert git(tmp_path / "notas", "status", "--porcelain").stdout == ""  # in the first commit


def test_github_needs_git(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    code, output = run_new(tmp_path, monkeypatch, "notas", "--no-input", "--github", "--no-git")

    assert code == 1
    assert "--github needs the Git repository" in output


def test_compose_refuses_a_project_folder_docker_cannot_see(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path
) -> None:
    import yaml

    code, output = run_new(tmp_path, monkeypatch, "notas", "--no-input")

    assert code == 0, output
    compose = yaml.safe_load((tmp_path / "notas" / "compose.yaml").read_text())
    mount = compose["services"]["app"]["volumes"][0]
    # Without this, Docker mounts an empty folder when it cannot see the project.
    assert mount == {
        "type": "bind",
        "source": ".",
        "target": "/workspace",
        "bind": {"create_host_path": False},
    }
