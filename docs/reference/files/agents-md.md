# `AGENTS.md`

> **Status:** implemented. The example is shortened; the files in `src/ankor/packs/java/template/` are the full version.

## What it is

Markdown instructions read by AI coding agents (Codex, OpenCode, Cursor and, through `CLAUDE.md`, Claude Code).

## Purpose

Tells the agent how the project works, which commands to use, the conventions to follow and when a task is done.

Rendered from `AGENTS.md.j2` with the values of `.ankor.yaml`: sections Commands, Definition of done (including the coverage thresholds), Structure (including the starting-point class to replace), Conventions (one line per active analysis tool only), Way of working, Do not (with the reason for each rule) and Dependencies (the policy for updates that break the build). The generated part sits between `<!-- ankor:begin -->` and `<!-- ankor:end -->`; "Project notes" below it belongs to the team. `ankor new` also prints where `AGENTS.md` is, because an agent that created the project may not load its `CLAUDE.md` mid-session.

## Example

```markdown
<!-- ankor:begin — generated, do not edit by hand -->
# notas
## Commands
- Verify: `ankor check` (`--fast` while working, `--json` for structured errors)
- A task is done when `ankor check` passes
## Rules
- Minimum coverage: 80% lines, 70% branches
- Never weaken or delete tests to make them pass
- Do not edit the Dockerfile, compose.yaml or .devcontainer/; describe needed changes in the pull request
<!-- ankor:end -->

## Project notes
- (written by the team)
```

## Ownership

- **Edited after generation by:** the team. The generated block is written once by `ankor new` (`ankor regenerate`, which would update it, is not implemented); the "Project notes" section is for the team's own additions.
- **May the `ankor task` agent change it?** No.

## See also

- [ADR-0059](../../explanation/adr/0059-content-of-agents-md.md)
- [ADR-0023](../../explanation/adr/0023-how-agents-discover-and-use-the-harness.md)
- [AGENTS.md](https://agents.md) (official documentation)
- [Overview of generated files](../generated-project.md)
