---
status: proposed
date: 2026-11-24
---

# ADR-0054: Headless mode and task input

## Context and problem statement

In `harness task`, the agent runs without an interface; the request content, task source and follow-up attempts must be defined.

## Decision drivers

* per-project instructions
* traceable issue-to-pull-request cycle
* fewer repeated attempts

## Considered options

* Fixed prompt, new session per attempt
* Prompt template editable per project
* Task from text, file or issue
* Session continuation

## Decision outcome

Chosen options: "Prompt template editable per project", "Task from text, file or issue", "Session continuation", because it combines flexibility, traceability and efficiency; `--issue` has the lowest priority of the three.

The request is rendered from `.harness/prompts/task.md.j2` (task, read `AGENTS.md`, run `harness check --json`, stay inside the project, use Conventional Commits). The task comes from text, `--file` or `--issue N` (via `gh`; the pull request includes `Closes #N`). Follow-up attempts resume the same session with only the errors, using the adapter's optional `resume` command, or start a new session otherwise.

### Consequences

* Bad, because the most work of the options considered

### Confirmation

Tests with a simulated agent for each task source.

## Pros and cons of the options

### Fixed prompt, new session per attempt

* Good, because predictable
* Bad, because the agent forgets what it tried

### Prompt template editable per project (chosen)

* Good, because each team adapts it
* Bad, because a poorly edited template degrades behaviour

### Task from text, file or issue (chosen)

* Good, because closes the issue on merge
* Bad, because depends on `gh`

### Session continuation (chosen)

* Good, because faster correction
* Bad, because may lock the agent into a bad approach

## More information

* Decision 46 in the decision plan ([roadmap](../../roadmap.md)).
