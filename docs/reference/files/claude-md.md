# `CLAUDE.md`

> **Status:** specification. The example is illustrative.

## What it is

Instruction file read by Claude Code when it starts in the project folder.

## Purpose

Imports `AGENTS.md`, so the instructions are written only once.

## Example

```markdown
@AGENTS.md
```

## Ownership

- **Edited after generation by:** Nobody.
- **May the `harness task` agent change it?** No.

## Notes

See the Claude Code documentation on memory and `CLAUDE.md` files.

## See also

- [ADR-0023](../../explanation/adr/0023-how-agents-discover-and-use-the-harness.md)
- [Overview of generated files](../generated-project.md)
