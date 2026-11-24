# `.claude/`

> **Status:** specification. The example is illustrative.

## What it is

Claude Code configuration folder: custom commands (`/check`, `/task`) and skills.

## Purpose

Gives Claude Code users shortcuts and detailed instructions that are loaded only when relevant.

## Example

```text
.claude/
├── commands/
│   ├── check.md      # /check → runs harness check --json and summarises the errors
│   └── task.md       # /task <description> → harness task
└── skills/
    └── harness/      # how to use the harness in this project
```

## Ownership

- **Edited after generation by:** The team.
- **May the `harness task` agent change it?** No.

## Notes

See the Claude Code documentation on custom commands and skills.

## See also

- [ADR-0023](../../explanation/adr/0023-how-agents-discover-and-use-the-harness.md)
- [Overview of generated files](../generated-project.md)
