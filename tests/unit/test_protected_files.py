"""Which paths the task agent may not change (ADR-0081)."""

import pytest

from ankor.services.protected_files import is_protected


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
