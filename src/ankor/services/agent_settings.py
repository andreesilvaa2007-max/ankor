"""The permissions and hooks of the task agent (ADR-0057, ADR-0058, ADR-0080, ADR-0081).

Before each attempt, Ankor writes ``.ankor/agent-settings.json`` in the project and
passes it to Claude Code with ``--settings``. It only applies to the task agent,
never to a person's own Claude Code sessions. The file is ignored by Git.

These rules are a **first line of defence, not a security boundary**: the agent
may run the build tool (``./mvnw``), and the build runs whatever ``pom.xml`` says,
so in the worst case the agent can write any file under ``/workspace``. The real
boundary is on the host (ADR-0081): the project's ``.git`` is read-only in the
agent's container, Ankor makes the commits itself with Git hooks disabled, and
after each attempt it restores any protected file the agent changed before it
runs anything else.

**Allowed:** editing project files, the pack's build tool and read-only Git
commands (``diff``, ``status``, ``log``).

**Denied** (deny rules win over allow rules, in every permission mode):
publishing or destroying work (``git push``, ``git commit``, ``git reset``),
downloads with ``curl`` or ``wget``, reading secrets, and editing the files
people own (:data:`PROTECTED`).

**Hook:** after each edit the pack's formatter runs (``./mvnw spotless:apply``
when Spotless is enabled). Verification is not a hook: Ankor runs ``ankor check``
from the host after each attempt and sends the errors back (ADR-0080).
"""

import json
import shlex
from pathlib import Path
from typing import Any

from ankor.models.pack import Pack
from ankor.models.project_config import ProjectConfig

SETTINGS_FILE = Path(".ankor") / "agent-settings.json"

# Files and folders the agent may not change (ADR-0057, ADR-0065, ADR-0081). The
# same list is checked on the host after each attempt (see `ankor task`).
PROTECTED = [
    # The container's configuration: whoever controls it controls what the
    # container (and Docker on the host) can see. Compose also reads override
    # files and .env on its own, so those are protected too.
    "Dockerfile",
    ".dockerignore",
    "compose.yaml",
    "compose.*",
    "docker-compose*",
    ".env",
    ".env.*",
    ".devcontainer/**",
    # Git's own data: hooks and configuration run code on the host.
    ".git/**",
    # The Maven Wrapper decides which Maven runs.
    "mvnw",
    "mvnw.cmd",
    ".mvn/**",
    # People's configuration and the agent's own instructions and settings.
    ".github/**",
    ".ankor.yaml",
    ".ankor/**",
    "AGENTS.md",
    "CLAUDE.md",
    ".claude/**",
]
DENIED_COMMANDS = [
    "Bash(git push *)",
    "Bash(git push)",
    "Bash(git commit *)",
    "Bash(git reset *)",
    "Bash(git remote *)",
    "Bash(git config *)",
    "Bash(rm -rf *)",
    "Bash(curl *)",
    "Bash(wget *)",
]
DENIED_READS = ["Read(./.env)", "Read(./.env.*)", "Read(**/*credentials*)"]
ALLOWED_GIT = [
    "Bash(git diff *)",
    "Bash(git diff)",
    "Bash(git status *)",
    "Bash(git status)",
    "Bash(git log *)",
]


def build_settings(pack: Pack, config: ProjectConfig) -> dict[str, Any]:
    """The settings for one task, as a dictionary ready to be written as JSON."""
    # The pack's build tool, taken from its first step (`./mvnw` for Java).
    tool = pack.steps[0].command[0]
    deny_edits = [f"{verb}({path})" for path in PROTECTED for verb in ("Edit", "Write")]
    settings: dict[str, Any] = {
        "permissions": {
            "allow": ["Edit", "Write", f"Bash({tool} *)", *ALLOWED_GIT],
            "deny": [*DENIED_COMMANDS, *DENIED_READS, *deny_edits],
        },
    }
    formatter = pack.agent_format
    enabled = set(config.analysis.tools) if config.analysis else set()
    if formatter is not None and (formatter.tool is None or formatter.tool in enabled):
        # Hooks run through a shell inside the container; failures are ignored so
        # a file that does not compile yet does not interrupt the agent.
        command = f"cd /workspace && {shlex.join(formatter.command)} >/dev/null 2>&1 || true"
        settings["hooks"] = {
            "PostToolUse": [
                {
                    "matcher": "Edit|Write|MultiEdit",
                    "hooks": [{"type": "command", "command": command}],
                }
            ]
        }
    return settings


def write_settings(project: Path, pack: Pack, config: ProjectConfig) -> Path:
    """Write the settings file into the project; return its path relative to the project."""
    path = project / SETTINGS_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(build_settings(pack, config), indent=2) + "\n", encoding="utf-8")
    return SETTINGS_FILE
