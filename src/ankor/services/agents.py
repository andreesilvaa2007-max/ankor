"""Load agent adapters and turn their output into Python values (ADR-0053).

Adapters are YAML files shipped in ``src/ankor/agents/``. This module:

* loads and validates one by name (:func:`load_adapter`);
* builds the exact command for an attempt, filling in its placeholders
  (:func:`build_command`);
* reads what the agent printed into an :class:`AgentResult` (:func:`parse_output`).

It never runs the agent: ``ankor task`` does, through the Docker service, so the
agent always works inside the project's container.
"""

import json
import re
from dataclasses import dataclass
from importlib import resources
from pathlib import Path

from ankor.errors import AnkorError
from ankor.models.agent import AgentAdapter
from ankor.services.config_files import load_yaml_model

PLACEHOLDER = re.compile(r"\{([a-z_]+)\}")


@dataclass(frozen=True)
class AgentResult:
    """What one run of the agent reported."""

    ok: bool  # False when the agent stopped on an error (limit reached, API error…)
    session_id: str | None  # used to continue the same session in the next attempt
    cost_usd: float  # 0.0 when the agent does not report a cost
    turns: int
    summary: str  # the agent's final message, or why it stopped
    stop_reason: str  # "completed", "max_turns", "error"…


def agents_dir() -> Path:
    """The ``agents`` folder inside the installed ``ankor`` package."""
    return Path(str(resources.files("ankor") / "agents"))


def load_adapter(name: str, folder: Path | None = None) -> AgentAdapter:
    """Load and validate ``agents/<name>.yaml``."""
    base = (folder or agents_dir()).resolve()
    path = (base / f"{name}.yaml").resolve()
    if path.parent != base:  # a name such as "../x" must not leave the agents folder
        raise AnkorError(f"Invalid agent name '{name}'.")
    if not path.is_file():
        available = sorted(p.stem for p in (folder or agents_dir()).glob("*.yaml"))
        raise AnkorError(
            f"Unknown agent '{name}'.", hint=f"Available agents: {', '.join(available) or 'none'}."
        )
    return load_yaml_model(path, AgentAdapter)


def build_command(
    adapter: AgentAdapter,
    *,
    prompt: str,
    max_turns: int,
    settings: str,
    session_id: str | None = None,
) -> list[str]:
    """The command for one attempt; with ``session_id``, it continues that session."""
    values = {
        "prompt": prompt,
        "max_turns": str(max_turns),
        "settings": settings,
        "session_id": session_id or "",
    }
    words = [*adapter.command, *(adapter.resume if session_id else [])]
    # Each placeholder is replaced inside its own word, so a prompt with spaces or
    # quotes stays one argument: the command never goes through a shell.
    return [PLACEHOLDER.sub(lambda m: values.get(m.group(1), m.group(0)), w) for w in words]


def parse_output(adapter: AgentAdapter, stdout: str) -> AgentResult:
    """Read the agent's output; anything unreadable becomes a failed result."""
    if adapter.output == "claude-json":
        return parse_claude_json(stdout)
    raise AnkorError(f"Unknown output format '{adapter.output}'.")  # pragma: no cover


def parse_claude_json(stdout: str) -> AgentResult:
    """Read Claude Code's ``--output-format json`` result.

    The output is one JSON object with, among others, ``subtype`` ("success" or
    "error_max_turns", "error_max_budget_usd"…), ``is_error``, ``session_id``,
    ``total_cost_usd``, ``num_turns`` and ``result`` (the final message).
    """
    try:
        # The JSON object is the last thing printed; earlier lines may be warnings.
        start = stdout.rindex("\n{") + 1 if "\n{" in stdout else stdout.index("{")
        data = json.loads(stdout[start:])
    except ValueError:
        return AgentResult(
            ok=False,
            session_id=None,
            cost_usd=0.0,
            turns=0,
            summary=stdout.strip()[-500:] or "the agent printed nothing",
            stop_reason="unreadable output",
        )
    subtype = str(data.get("subtype", ""))
    is_error = bool(data.get("is_error")) or subtype.startswith("error")
    return AgentResult(
        ok=not is_error,
        session_id=data.get("session_id"),
        cost_usd=float(data.get("total_cost_usd") or 0.0),
        turns=int(data.get("num_turns") or 0),
        summary=str(data.get("result") or ", ".join(data.get("errors") or []) or subtype),
        stop_reason=subtype.removeprefix("error_") if is_error else "completed",
    )
