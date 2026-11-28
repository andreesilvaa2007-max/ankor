# `.ankor/prompts/task.md.j2`

> **Status:** implemented. The example is shortened; the files in `src/ankor/packs/java/template/` are the full version.

## What it is

Jinja2 template of the request that `ankor task` sends to the agent.

## Purpose

Lets each team adapt the instructions given to the agent in headless mode.

The file is itself a Jinja2 template of the generated project, so `ankor new` copies it without rendering (`copy_only` in the pack's `pack.yaml`); `ankor task` fills in `{{ request }}` when a task runs.

## Example

```jinja
Task: {{ request }}

Read AGENTS.md before you start.
When you finish, run `ankor check --json` and fix any errors.
Do not change files outside the project. Use Conventional Commits.
```

## Ownership

- **Edited after generation by:** The team.
- **May the `ankor task` agent change it?** No.

## See also

- [ADR-0054](../../explanation/adr/0054-headless-mode-and-task-input.md)
- [Jinja2](https://jinja.palletsprojects.com/) (official documentation)
- [Overview of generated files](../generated-project.md)
