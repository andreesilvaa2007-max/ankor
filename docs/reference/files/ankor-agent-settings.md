# `.ankor/agent-settings.json`

> **Status:** specification. The example is illustrative.

## What it is

Permissions and hooks for the `ankor task` agent, generated for every task.

## Purpose

Applies least privilege to the automated agent and gives it immediate feedback, without affecting interactive sessions.

## Example

```json
{
  "permissions": {
    "allow": ["Edit", "Bash(ankor check:*)", "Bash(./mvnw:*)", "Bash(git commit:*)"],
    "deny": ["Bash(git push:*)", "Bash(curl:*)", "Read(.env)", "Edit(AGENTS.md)", "Edit(.github/**)",
             "Edit(Dockerfile)", "Edit(compose.yaml)", "Edit(.devcontainer/**)"]
  },
  "hooks": { "PostToolUse": ["…ankor check --fast…"], "Stop": ["…ankor check…"] }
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
