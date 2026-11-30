"""The format of ``agents/<name>.yaml``: how Ankor drives one coding agent (ADR-0053).

An adapter tells Ankor, for one agent CLI (Claude Code, Codex…):

* how to run it without a person (``command``), with placeholders Ankor fills in:
  ``{prompt}``, ``{max_turns}`` and ``{settings}`` (the permissions file);
* how to continue the same session with a follow-up message (``resume``, which
  adds ``{session_id}``), so a later attempt keeps what the agent already knows;
* how to log in and check the login (``login``, ``status``);
* how to read its output (``output``: only ``claude-json`` is understood so far).

Example (``agents/claude.yaml``)::

    name: claude
    description: Claude Code
    command: [claude, -p, "{prompt}", --output-format, json, --max-turns, "{max_turns}"]
    resume: [--resume, "{session_id}"]
    login: [claude, auth, login]
    status: [claude, auth, status, --text]
    output: claude-json
"""

from typing import Literal

from pydantic import Field

from ankor.models.pack import StrictModel


class AgentAdapter(StrictModel):
    """A complete, validated ``agents/<name>.yaml``."""

    name: str = Field(pattern=r"^[a-z][a-z0-9-]*$")
    description: str
    command: list[str] = Field(min_length=1, description="Headless command, with placeholders.")
    resume: list[str] = Field(
        default_factory=list, description="Words added to `command` to continue a session."
    )
    login: list[str] = Field(min_length=1, description="Interactive login command.")
    status: list[str] = Field(min_length=1, description="Command that shows the login state.")
    output: Literal["claude-json"] = Field(description="How the command's output is read.")
