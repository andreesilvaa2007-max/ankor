# `.harness/prompts/task.md.j2`

> **Status:** specification. The example is illustrative.

## What it is

Jinja2 template of the request that `harness task` sends to the agent.

## Purpose

Lets each team adapt the instructions given to the agent in headless mode.

## Example

```jinja
Task: {{ request }}

Read AGENTS.md before you start.
When you finish, run `harness check --json` and fix any errors.
Do not change files outside the project. Use Conventional Commits.
```

## Ownership

- **Edited after generation by:** The team.
- **May the `harness task` agent change it?** No.

## See also

- [ADR-0054](../../explanation/adr/0054-headless-mode-and-task-input.md)
- [Jinja2](https://jinja.palletsprojects.com/) (official documentation)
- [Overview of generated files](../generated-project.md)
