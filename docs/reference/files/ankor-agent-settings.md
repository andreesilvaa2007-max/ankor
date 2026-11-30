# `.ankor/agent-settings.json`

> **Status:** implemented. The example is shortened; `src/ankor/services/agent_settings.py` writes the full file.

## What it is

Permissions and hooks for the `ankor task` agent, generated for every task.

## Purpose

Applies least privilege to the automated agent without affecting a person's own Claude Code sessions. Ankor rewrites it before every attempt. These rules are a first line of defence only: the security boundary is on the host (ADR-0081), where the agent's `.git` and `.ankor` are read-only, Ankor makes the commits and every protected file is restored after each attempt. Verification is not a hook: Ankor runs `ankor check` from the host after each attempt (ADR-0080).

## Example

```json
{
  "permissions": {
    "allow": ["Edit", "Write", "Bash(./mvnw *)", "Bash(git diff *)", "Bash(git status *)", "Bash(git log *)"],
    "deny": ["Bash(git push *)", "Bash(git commit *)", "Bash(curl *)", "Read(./.env)",
             "Edit(Dockerfile)", "Edit(compose.*)", "Edit(.env)", "Edit(.git/**)", "Edit(.mvn/**)",
             "Edit(.github/**)", "Edit(.ankor/**)", "Edit(AGENTS.md)", "…"]
  },
  "hooks": {
    "PostToolUse": [{"matcher": "Edit|Write|MultiEdit",
                     "hooks": [{"type": "command", "command": "cd /workspace && ./mvnw --quiet spotless:apply …"}]}]
  }
}
```

## Ownership

- **Edited after generation by:** Nobody (regenerated for every task).
- **May the `ankor task` agent change it?** No.

## Notes

The example is illustrative; the exact syntax follows the agent's settings format and is defined by its adapter.

## See also

- [ADR-0057](../../explanation/adr/0057-agent-permissions.md)
- [ADR-0058](../../explanation/adr/0058-claude-code-hooks.md)
- [ADR-0065](../../explanation/adr/0065-agent-access-to-environment-configuration.md)
- [Overview of generated files](../generated-project.md)
