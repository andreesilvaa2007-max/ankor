---
status: superseded by ADR-0080 (the Stop hook part)
date: 2026-11-24
---

# ADR-0058: Claude Code hooks

## Context and problem statement

Claude Code hooks run during the agent session and their output is returned to the agent.

## Decision drivers

* immediate feedback
* prevent premature completion

## Considered options

* No hooks
* Format after each edit
* Plus `check --fast` after each edit
* Plus a `Stop` hook requiring a full `check`
* Plus a light version for interactive sessions

## Decision outcome

Chosen option: "Plus a `Stop` hook requiring a full `check`", because it gives immediate feedback and prevents finishing while `check` fails.

In the task agent's settings: `PostToolUse` on edits formats the file and runs `ankor check --fast`; `Stop` runs the full `ankor check` and only allows completion when it passes. Each blocked `Stop` counts as one attempt towards `max_attempts`.

### Consequences

* Good, because a single attempt limit
* Bad, because `--fast` must actually be fast

### Confirmation

Tests check the generated hooks.

## Pros and cons of the options

### No hooks

* Good, because simple
* Bad, because slow feedback

### Format after each edit

* Good, because no formatting errors
* Bad, because formatting only

### Plus `check --fast` after each edit

* Good, because fastest feedback
* Bad, because each edit waits

### Plus a `Stop` hook requiring a full `check` (chosen)

* Good, because the agent cannot finish with a failing `check`
* Bad, because must be coordinated with the attempt limit

### Plus a light version for interactive sessions

* Good, because feedback for people too
* Bad, because two configurations

## More information

* Decision 50 in the decision plan ([roadmap](../../roadmap.md)).
