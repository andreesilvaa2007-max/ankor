"""Tests for agent adapters, the agent's settings and `ankor agent`.

No test runs a real agent (AGENTS.md): Claude Code's output is written by hand,
following its documented JSON result.
"""

import json
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pytest

import ankor.commands.agent as agent_command
from ankor.errors import AnkorError
from ankor.models.pack import Pack
from ankor.models.project_config import ProjectConfig
from ankor.options import GlobalOptions
from ankor.services.agent_settings import build_settings
from ankor.services.agents import build_command, load_adapter, parse_output
from ankor.services.packs import load_pack
from ankor.services.process import CommandResult


def test_the_claude_adapter_is_valid() -> None:
    adapter = load_adapter("claude")

    assert adapter.name == "claude"
    assert adapter.login == ["claude", "auth", "login"]


def test_an_unknown_agent_lists_the_available_ones() -> None:
    with pytest.raises(AnkorError) as raised:
        load_adapter("robot")

    assert raised.value.hint is not None and "claude" in raised.value.hint


def test_the_first_attempt_command_fills_the_placeholders() -> None:
    command = build_command(
        load_adapter("claude"), prompt="Add a 'sum' command", max_turns=30, settings="s.json"
    )

    assert command[:3] == ["claude", "-p", "Add a 'sum' command"]  # one argument, quotes kept
    assert command[command.index("--max-turns") + 1] == "30"
    assert command[command.index("--settings") + 1] == "s.json"
    assert "--resume" not in command


def test_a_follow_up_attempt_resumes_the_session() -> None:
    command = build_command(
        load_adapter("claude"), prompt="Fix", max_turns=30, settings="s", session_id="abc-123"
    )

    assert command[-2:] == ["--resume", "abc-123"]


def claude_json(**fields: Any) -> str:
    """A Claude Code JSON result with the given fields."""
    base = {"type": "result", "subtype": "success", "is_error": False, "session_id": "s1"}
    return json.dumps({**base, **fields})


def test_a_successful_run_is_read() -> None:
    result = parse_output(
        load_adapter("claude"),
        "warning: something\n" + claude_json(total_cost_usd=0.42, num_turns=7, result="Done."),
    )

    assert result.ok and result.session_id == "s1"
    assert (result.cost_usd, result.turns, result.summary) == (0.42, 7, "Done.")
    assert result.stop_reason == "completed"


def test_reaching_the_turn_limit_is_a_failed_run() -> None:
    output = claude_json(subtype="error_max_turns", is_error=True, num_turns=30, errors=["max"])

    result = parse_output(load_adapter("claude"), output)

    assert not result.ok
    assert result.stop_reason == "max_turns"


def test_unreadable_output_is_a_failed_run() -> None:
    result = parse_output(load_adapter("claude"), "Error: not logged in")

    assert not result.ok
    assert result.stop_reason == "unreadable output"
    assert "not logged in" in result.summary


def java_pack_and_config(tools: list[str]) -> tuple[Pack, ProjectConfig]:
    """The real Java pack and a configuration with the given tools."""
    config = ProjectConfig.model_validate(
        {
            "ankor_version": "0.1.0",
            "created_at": "2026-11-30T10:00:00Z",
            "project": {"name": "demo", "package": "pt.demo"},
            "pack": "java",
            "analysis": {"profile": "custom", "tools": tools},
        }
    )
    return load_pack("java").pack, config


def test_the_agent_may_edit_and_commit_but_not_push() -> None:
    settings = build_settings(*java_pack_and_config(["spotless"]))

    allow, deny = settings["permissions"]["allow"], settings["permissions"]["deny"]
    assert "Edit" in allow and "Bash(./mvnw *)" in allow and "Bash(git diff)" in allow
    # Ankor makes the commits on the host (ADR-0081); the agent only reads Git.
    assert "Bash(git commit *)" in deny and "Bash(git push *)" in deny and "Bash(curl *)" in deny
    assert "Read(./.env)" in deny


@pytest.mark.parametrize(
    "path", ["Dockerfile", "compose.yaml", ".github/**", "AGENTS.md", ".ankor.yaml"]
)
def test_people_owned_files_cannot_be_edited(path: str) -> None:
    deny = build_settings(*java_pack_and_config([]))["permissions"]["deny"]

    assert f"Edit({path})" in deny and f"Write({path})" in deny


def test_the_formatter_hook_follows_the_spotless_tool() -> None:
    with_spotless = build_settings(*java_pack_and_config(["spotless"]))
    without = build_settings(*java_pack_and_config(["checkstyle"]))

    command = with_spotless["hooks"]["PostToolUse"][0]["hooks"][0]["command"]
    assert "./mvnw --quiet spotless:apply" in command
    assert "hooks" not in without


class FakeDocker:
    """Records `compose_run` calls and answers with a set result."""

    def __init__(self, code: int = 0, stdout: str = "") -> None:
        self.code, self.stdout = code, stdout
        self.calls: list[dict[str, Any]] = []

    def __call__(self, project: Path, command: Sequence[str], **kwargs: Any) -> CommandResult:
        self.calls.append({"command": list(command), **kwargs})
        return CommandResult(tuple(command), self.code, self.stdout, "", 0.0)


@pytest.fixture
def project(tmp_path: Path) -> Path:
    folder = tmp_path / "demo"
    folder.mkdir()
    (folder / ".ankor.yaml").write_text(
        "ankor_version: 0.1.0\ncreated_at: 2026-11-30T10:00:00Z\n"
        "project: {name: demo, package: pt.demo}\npack: java\n",
        encoding="utf-8",
    )
    return folder


def test_login_runs_interactively_in_the_container(
    project: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    fake = FakeDocker()
    monkeypatch.setattr(agent_command.docker, "compose_run", fake)

    code = agent_command.login(GlobalOptions(), start=project)

    assert code == 0
    assert fake.calls == [
        {"command": ["claude", "auth", "login"], "capture": False, "interactive": True}
    ]


def test_status_reports_a_missing_login(
    project: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(agent_command.docker, "compose_run", FakeDocker(1, "Not logged in"))

    code = agent_command.status(GlobalOptions(json_output=True), start=project)

    document = json.loads(capsys.readouterr().out)
    assert code == 1
    assert document["result"]["status"] == "Not logged in"


def test_an_agent_name_cannot_leave_the_agents_folder() -> None:
    with pytest.raises(AnkorError, match="Invalid agent name"):
        load_adapter("../../packs/java/pack")
