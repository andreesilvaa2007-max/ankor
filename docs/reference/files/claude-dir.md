# `.claude/`

> **Status:** implemented. The example is shortened; the files in `src/ankor/packs/java/template/` are the full version.

## What it is

Claude Code configuration folder: custom commands (`/check`, `/task`) and skills.

## Purpose

Gives Claude Code users shortcuts and detailed instructions that are loaded only when relevant.

`commands/check.md` (`/check`: runs `ankor check --json` and explains each failure without changing files), `commands/task.md` (`/task <description>`: runs `ankor task` and reports the result) and `skills/ankor/SKILL.md` (a short guide to verifying, running and fixing failures with Ankor, loaded by Claude Code when relevant).

## Example

```text
.claude/
├── commands/
│   ├── check.md      # /check → runs ankor check --json and summarises the errors
│   └── task.md       # /task <description> → ankor task
└── skills/
    └── ankor/      # how to use the harness in this project
```

## Ownership

- **Edited after generation by:** The team.
- **May the `ankor task` agent change it?** No.

## Notes

See the Claude Code documentation on custom commands and skills.

## See also

- [ADR-0023](../../explanation/adr/0023-how-agents-discover-and-use-the-harness.md)
- [Overview of generated files](../generated-project.md)
