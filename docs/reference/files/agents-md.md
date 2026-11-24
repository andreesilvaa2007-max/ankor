# `AGENTS.md`

> **Status:** specification. The example is illustrative.

## What it is

Markdown instructions read by AI coding agents (Codex, OpenCode, Cursor and, through `CLAUDE.md`, Claude Code).

## Purpose

Tells the agent how the project works, which commands to use, the conventions to follow and when a task is done.

## Example

```markdown
<!-- harness:begin — generated, do not edit by hand -->
# notas
## Commands
- Verify: `harness check` (`--fast` while working, `--json` for structured errors)
- A task is done when `harness check` passes
## Rules
- Minimum coverage: 80% lines, 70% branches
- Never weaken or delete tests to make them pass
- Do not edit the Dockerfile, compose.yaml or .devcontainer/; describe needed changes in the pull request
<!-- harness:end -->

## Project notes
- (written by the team)
```

## Ownership

- **Edited after generation by:** Generated block: the harness (`harness regenerate`). "Project notes" section: the team.
- **May the `harness task` agent change it?** No.

## See also

- [ADR-0059](../../explanation/adr/0059-content-of-agents-md.md)
- [ADR-0023](../../explanation/adr/0023-how-agents-discover-and-use-the-harness.md)
- [AGENTS.md](https://agents.md) (official documentation)
- [Overview of generated files](../generated-project.md)
