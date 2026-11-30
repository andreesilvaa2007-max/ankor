"""End-to-end tests of the Python pack: real projects, real Docker, real tools (ADR-0038).

The same idea as ``test_java_project.py``: one project per analysis profile is
generated with ``ankor new`` (which ends with a first ``ankor check``), then, for
every tool of the profile, a file with a deliberate mistake is added and
``ankor check --step <step>`` must fail on that step, with the error's file and
line recognised.

Run with ``ANKOR_E2E=1 uv run pytest -m e2e``; ``ANKOR_E2E_PROFILES`` chooses the
profiles (default: ``recommended``).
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

# For each tool: the check step that must fail, and a module breaking its rule.
BROKEN = {
    "ruff": ("lint", "import os\n"),
    "mypy": ("types", "def half(n: int) -> int:\n    return n / 2\n"),
    "bandit": ("security", "def run(text: str) -> object:\n    return eval(text)\n"),
}
TOOLS = {"basic": ["ruff"], "recommended": ["ruff", "mypy"], "strict": ["ruff", "mypy", "bandit"]}


def ankor(project_parent: Path, *args: str) -> tuple[int, str]:
    """Run an ``ankor`` command in-process from ``project_parent``; return code and output."""
    old = Path.cwd()
    os.chdir(project_parent)
    try:
        result = CliRunner().invoke(cli, list(args))
    finally:
        os.chdir(old)
    return result.exit_code, result.output


def check_json(project: Path, *args: str) -> tuple[int, dict[str, object]]:
    """Run ``ankor check --json`` in the project; return the exit code and the document."""
    code, output = ankor(project, "check", "--json", *args)
    return code, json.loads(output)


@pytest.fixture(scope="module", params=PROFILES)
def project(
    request: pytest.FixtureRequest, tmp_path_factory: pytest.TempPathFactory
) -> Iterator[Path]:
    """A project generated once per profile, removed with its Docker image at the end."""
    profile: str = request.param
    parent = tmp_path_factory.mktemp(f"e2e-python-{profile}")
    gitconfig = parent / "gitconfig"  # never the developer's own Git configuration
    gitconfig.write_text("[user]\n\tname = E2E\n\temail = e2e@example.com\n", encoding="utf-8")
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("GIT_CONFIG_GLOBAL", str(gitconfig))
        patch.setenv("GIT_CONFIG_NOSYSTEM", "1")
        name = f"demo-py-{profile}"
        code, output = ankor(
            parent, "new", name, "--no-input", "--lang", "python", "--analysis-profile", profile
        )
        assert code == 0, output  # includes the first `ankor check`
        path = parent / name
        path.joinpath(".profile").write_text(profile, encoding="utf-8")
        yield path
    run_command(["docker", "compose", "down", "--volumes", "--rmi", "local"], cwd=path)


def test_a_new_python_project_passes_ankor_check(project: Path) -> None:
    code, document = check_json(project)

    assert code == 0, document
    status = run_command(["git", "status", "--porcelain", "--untracked-files=no"], cwd=project)
    assert status.stdout == ""  # uv.lock and every committed file unchanged


def test_each_python_tool_catches_its_mistake(project: Path) -> None:
    profile = project.joinpath(".profile").read_text(encoding="utf-8")
    module = next((project / "src").iterdir())  # the package folder
    for tool in TOOLS[profile]:
        step, source = BROKEN[tool]
        broken = module / "bad.py"
        broken.write_text(source, encoding="utf-8")
        try:
            code, document = check_json(project, "--step", step)
        finally:
            broken.unlink()
        steps = document["steps"]
        assert isinstance(steps, list)
        assert code == 1, f"{tool}: {document}"
        assert steps[0]["status"] == "failed", f"{tool} did not fail the {step} step"
        assert any(error["file"].endswith("bad.py") for error in steps[0]["errors"]), steps[0]
