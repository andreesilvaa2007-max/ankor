---
status: accepted
date: 2026-11-30
---

# ADR-0080: Verification of the task agent from the host

## Context and problem statement

The task agent runs inside the project's container ([ADR-0017](0017-isolated-environment.md), [ADR-0057](0057-agent-permissions.md)), but Ankor is installed on the host, so `ankor check` does not exist inside the container. [ADR-0058](0058-claude-code-hooks.md) relied on it: its `Stop` hook ran the full `ankor check` inside the agent's session, and `AGENTS.md` told the agent to run `ankor check`. How does the agent's work get verified?

## Decision drivers

* a single implementation of the checks
* the agent stays isolated in the container
* feasible before the delivery date
* clear feedback to the agent

## Considered options

* Verification from the host between attempts
* A `Stop` hook with the pack's commands generated into the agent's settings
* Ankor installed inside the project image
* The agent runs on the host

## Decision outcome

Chosen option: "Verification from the host between attempts", because it reuses `ankor check` as it is, keeps the agent isolated and needs no new mechanism.

After each attempt, Ankor runs `ankor check` from the host. If it fails, Ankor continues the agent's session with only the errors, up to `max_attempts` ([ADR-0055](0055-attempt-limit-and-task-completion.md)). Inside the container the agent runs the pack's commands directly while it works (`./mvnw test` for Java); `AGENTS.md` lists them, generated from the pack's steps. The `PostToolUse` hook of ADR-0058 remains and runs the pack's formatter after each edit; the `Stop` hook is replaced by this loop.

### Consequences

* Good, because the checks exist only in `ankor check`, which is already tested end to end.
* Good, because the agent never needs Ankor or Docker inside its container.
* Bad, because the agent learns about failures at the end of an attempt instead of before it stops.

### Confirmation

Unit tests of `ankor task` with a fake agent: a failing check makes Ankor resume the session with the errors; a passing check ends the task.

## Pros and cons of the options

### Verification from the host between attempts (chosen)

* Good, because one implementation of the checks
* Bad, because feedback only between attempts

### A `Stop` hook with the pack's commands generated into the agent's settings

* Good, because the agent cannot stop while a check fails
* Bad, because the checks are duplicated in a shell command, and output patterns such as LiquidJava's are hard to express

### Ankor installed inside the project image

* Good, because `ankor check` works everywhere, as `AGENTS.md` says
* Bad, because Ankor is private and not on PyPI, so the image cannot install it; larger image

### The agent runs on the host

* Good, because everything works as it is
* Bad, because the agent would see the whole computer

## More information

* Supersedes the `Stop` hook part of [ADR-0058](0058-claude-code-hooks.md).
