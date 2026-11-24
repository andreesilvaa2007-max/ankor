# `.gitignore`

> **Status:** specification. The example is illustrative.

## What it is

List of files and folders that Git ignores.

## Purpose

Keeps build output, logs and secrets out of the repository.

## Example

```gitignore
target/
.env
.harness/logs/
.harness/tasks/
.harness/profiles/
```

## Ownership

- **Edited after generation by:** The team.
- **May the `harness task` agent change it?** Yes.

## See also

- [ADR-0051](../../explanation/adr/0051-logging-verbose-and-debug-modes.md)
- [ADR-0056](../../explanation/adr/0056-agent-credentials-in-the-container.md)
- [gitignore](https://git-scm.com/docs/gitignore) (official documentation)
- [Overview of generated files](../generated-project.md)
