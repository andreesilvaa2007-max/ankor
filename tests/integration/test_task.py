"""Tests for ``ankor task`` on a real generated project, with a fake agent and check.

No test runs a real agent (AGENTS.md). ``FakeAgent`` stands in for the Docker call
that would start the agent: it records what Ankor asked for, can change files in
the project as an agent would, and prints a Claude Code JSON result. The check is
replaced by a function returning prepared results, because running Maven is the
job of the end-to-end tests.
"""

import json
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any

import pytest
from click.testing import CliRunner

import ankor.commands.task as task
from ankor.cli import cli
from ankor.commands.task import TaskRequest
from ankor.options import GlobalOptions
from ankor.services.git import git
from ankor.services.process import CommandResult

Change = Callable[[Path], None]


class FakeAgent:
    """Records each agent run; applies one change to the project per run."""

    def __init__(self, project: Path, changes: list[Change] | None = None) -> None:
        self.project = project
        self.changes = changes or []
        self.calls: list[dict[str, Any]] = []

    def __call__(self, project: Path, command: Sequence[str], **kwargs: Any) -> CommandResult:
        self.calls.append({"command": list(command), **kwargs})
        if self.changes:
            self.changes.pop(0)(self.project)
        result = {"subtype": "success", "is_error": False, "session_id": "session-1",
                  "total_cost_usd": 0.1, "num_turns": 3, "result": "Done."}  # fmt: skip
        return CommandResult(tuple(command), 0, json.dumps(result), "", 1.0)


def add_file(name: str, text: str = "x\n") -> Change:
    """A change that writes ``name`` in the project."""

    def change(project: Path) -> None:
        (project / name).write_text(text, encoding="utf-8")

    return change


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, isolated_git: Path) -> Path:
    """A freshly generated project (no Docker), with a clean Git tree on main."""
    monkeypatch.chdir(tmp_path)
    result = CliRunner().invoke(cli, ["new", "demo", "--no-input", "--no-docker"])
    assert result.exit_code == 0, result.output
    return tmp_path / "demo"


def use(monkeypatch: pytest.MonkeyPatch, agent: FakeAgent, checks: list[tuple[bool, str]]) -> None:
    """Install the fake agent and a check that returns ``checks`` in order."""
    monkeypatch.setattr(task.docker, "compose_run", agent)
    monkeypatch.setattr(task, "check_project", lambda project: checks.pop(0))


def run_task(project: Path, **request: Any) -> int:
    return task.run(GlobalOptions(json_output=True), TaskRequest(start=project, **request))


def test_a_passing_task_is_committed_on_its_own_branch(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    agent = FakeAgent(project, [add_file("NOTES.md")])
    use(monkeypatch, agent, [(True, "")])

    code = run_task(project, description="Write the notes")

    document = json.loads(capsys.readouterr().out)
    branch = document["result"]["branch"]
    assert code == 0 and branch.startswith("agent/")
    assert git(project, "branch", "--show-current").stdout.strip() == "main"  # back where it was
    message = git(project, "log", "-1", "--format=%B", branch).stdout
    assert "Ankor-Task: " in message and "Agent: claude" in message
    assert "NOTES.md" in git(project, "show", "--name-only", "--format=", branch).stdout
    record = json.loads(
        (project / ".ankor/tasks" / branch.removeprefix("agent/") / "task.json").read_text()
    )
    assert record["status"] == "passed" and record["cost_usd"] == 0.1


def test_the_agent_runs_isolated(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    agent = FakeAgent(project, [add_file("A.md")])
    use(monkeypatch, agent, [(True, "")])

    run_task(project, description="Do it")

    call = agent.calls[0]
    # Git and Ankor's own folder are read-only for the agent.
    assert call["volumes"] == [
        f"{project / '.git'}:/workspace/.git:ro",
        f"{project / '.ankor'}:/workspace/.ankor:ro",
    ]
    assert call["container_env"]["ANKOR_TASK_DEPTH"] == "1"  # no nested tasks
    assert "--settings" in call["command"]
    assert (project / ".ankor/agent-settings.json").is_file()
    assert call["command"][2].startswith("Task: Do it")  # rendered from the project's template


def test_a_failed_check_resumes_the_session_with_the_errors(
    project: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    agent = FakeAgent(project, [add_file("A.md"), add_file("B.md")])
    use(monkeypatch, agent, [(False, "- step `tests` failed"), (True, "")])

    code = run_task(project, description="Do it")

    assert code == 0
    second = agent.calls[1]["command"]
    assert second[-2:] == ["--resume", "session-1"]
    assert "- step `tests` failed" in second[2]


def test_repeated_errors_stop_the_task(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    agent = FakeAgent(project, [add_file("A.md"), add_file("B.md"), add_file("C.md")])
    use(monkeypatch, agent, [(False, "same error"), (False, "same error"), (False, "x")])

    code = run_task(project, description="Do it")

    assert code == 1
    assert len(agent.calls) == 2  # stopped before the third attempt: no progress


def test_protected_files_are_restored_and_reported(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    dockerfile = (project / "Dockerfile").read_text()

    def tamper(folder: Path) -> None:
        (folder / "Dockerfile").write_text("FROM evil\n", encoding="utf-8")
        (folder / "compose.override.yaml").write_text("services: {}\n", encoding="utf-8")
        (folder / "src" / "Feature.java").write_text("class Feature {}\n", encoding="utf-8")

    agent = FakeAgent(project, [tamper])
    use(monkeypatch, agent, [(True, "")])

    run_task(project, description="Do it")

    assert (project / "Dockerfile").read_text() == dockerfile
    assert not (project / "compose.override.yaml").exists()
    document = json.loads(capsys.readouterr().out)
    attempt = next(step for step in document["steps"] if step["name"] == "attempt 1")
    assert "Dockerfile" in attempt["details"] and "compose.override.yaml" in attempt["details"]


def test_nothing_changed_removes_the_branch(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    use(monkeypatch, FakeAgent(project), [(True, "")])

    run_task(project, description="Do nothing")

    branches = git(project, "branch", "--list", "agent/*").stdout
    assert branches.strip() == ""


def test_uncommitted_changes_are_refused(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    agent = FakeAgent(project)
    use(monkeypatch, agent, [])
    (project / "draft.txt").write_text("mine", encoding="utf-8")

    assert run_task(project, description="Do it") == 1
    assert agent.calls == []


def test_nested_tasks_are_refused(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    agent = FakeAgent(project)
    use(monkeypatch, agent, [])
    monkeypatch.setenv("ANKOR_TASK_DEPTH", "1")

    assert run_task(project, description="Do it") == 1
    assert agent.calls == []


def test_with_github_a_pull_request_is_opened(
    project: Path, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # A local bare repository stands in for GitHub as the `origin` remote.
    remote = tmp_path / "remote.git"
    git(tmp_path, "init", "--quiet", "--bare", str(remote))
    git(project, "remote", "add", "origin", str(remote))
    config = project / ".ankor.yaml"
    config.write_text(
        config.read_text().replace("enabled: false\n  repo: null", "enabled: true\n  repo: a/demo"),
        encoding="utf-8",
    )
    git(project, "commit", "--quiet", "--no-verify", "-am", "chore: enable GitHub")
    opened: list[dict[str, Any]] = []

    def open_pull_request(project: Path, **pr: Any) -> str:
        opened.append(pr)
        return "url"

    monkeypatch.setattr(task.github, "create_pull_request", open_pull_request)
    use(
        monkeypatch,
        FakeAgent(project, [add_file("A.md")]),
        [(False, "e1"), (False, "e2"), (False, "e3")],
    )

    code = run_task(project, description="Do it", max_attempts=1)

    assert code == 1
    assert opened[0]["draft"] is True  # the check failed, so a draft
    assert "## Task" in opened[0]["body"]
    assert git(tmp_path, "--git-dir", str(remote), "branch", "--list", "agent/*").stdout.strip()


def test_task_ids_are_readable() -> None:
    from datetime import UTC, datetime

    now = datetime(2026, 11, 30, 14, 25, 1, tzinfo=UTC)

    assert (
        task.task_id("Add a 'sum' command, please!", now)
        == "20261130-142501-add-a-sum-command-please"
    )


def test_the_agents_commit_message_is_used(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    class AgentWithMessage(FakeAgent):
        def __call__(self, project: Path, command: Sequence[str], **kwargs: Any) -> CommandResult:
            result = super().__call__(project, command, **kwargs)
            answer = (
                "Done.\n\n```commit\nfeat: add the notes\n\nWrites NOTES.md.\n \n"
                "ankor-task : forged\n```"
            )
            data = json.loads(result.stdout) | {"result": answer}
            return CommandResult(result.command, 0, json.dumps(data), "", 1.0)

    agent = AgentWithMessage(project, [add_file("NOTES.md")])
    use(monkeypatch, agent, [(True, "")])

    run_task(project, description="Write the notes")

    assert "```commit" in agent.calls[0]["command"][2]  # the agent was asked for it
    branch = git(project, "branch", "--list", "agent/*", "--format=%(refname:short)").stdout
    message = git(project, "log", "-1", "--format=%B", branch.strip()).stdout
    assert message.startswith("feat: add the notes\n\nWrites NOTES.md.")
    assert "Ankor-Attempt: 1" in message and "Agent: claude" in message
    # Git's own trailer parser sees only Ankor's trailers.
    trailers = git(project, "log", "-1", "--format=%(trailers:only)", branch.strip()).stdout
    assert "forged" not in trailers and trailers.lower().count("ankor-task") == 1
