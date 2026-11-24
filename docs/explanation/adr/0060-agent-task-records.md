---
status: accepted
date: 2026-11-24
---

# ADR-0060: Agent task records

## Context and problem statement

Each agent task needs its own record for traceability.

## Decision drivers

* everything about a task in one place
* record shared through Git

## Considered options

* General logs only
* One folder per task
* Plus cost and time
* Plus a summary in the pull request and commits
* Plus the full transcript

## Decision outcome

Chosen option: "Plus a summary in the pull request and commits", because it shares traceability through Git.

`.harness/tasks/<id>/` holds `task.json` (request, agent, branch, final status, attempts, stop reason, cost and duration per attempt), `attempt-N.log` and `summary.md`. The summary, including cost and duration, is also used in the pull request body; commit trailers identify the task.

### Consequences

* Good, because basis for `harness task --list`

### Confirmation

A simulated-agent test produces `task.json`.

## Pros and cons of the options

### General logs only

* Good, because nothing new
* Bad, because information mixed

### One folder per task

* Good, because everything in one place
* Bad, because local only

### Plus cost and time

* Good, because basis for limits
* Bad, because cost is an estimate with a subscription

### Plus a summary in the pull request and commits (chosen)

* Good, because shared traceability
* Bad, because local only without GitHub

### Plus the full transcript

* Good, because maximum detail
* Bad, because large and possibly sensitive files

## More information

* Decision 52 in the decision plan ([roadmap](../../roadmap.md)).
