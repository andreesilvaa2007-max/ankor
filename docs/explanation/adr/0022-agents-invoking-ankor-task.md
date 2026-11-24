---
status: accepted
date: 2026-11-23
---

# ADR-0022: Agents invoking `ankor task`

## Context and problem statement

A person's agent may run `ankor task`, which starts another agent. Risks: recursion, doubled cost and conflicting edits.

## Decision drivers

* allow useful delegation
* prevent recursion

## Considered options

* Forbidden
* Allowed with a maximum depth of 1
* Unrestricted
* Remove `ankor task`
* Forbidden, with proposals written to a file

## Decision outcome

Chosen option: "Allowed with a maximum depth of 1", because people talk naturally to their own agent, which can decide when to delegate, without the risk of recursion.

The harness sets `ANKOR_TASK_DEPTH` in the agent's container; `ankor task` refuses to run when the value is 1 or more.

### Consequences

* Good, because delegation is possible from the person's agent

### Confirmation

A test checks that `ankor task` refuses to run with `ANKOR_TASK_DEPTH=1`.

## Pros and cons of the options

### Forbidden

* Good, because simple and safe
* Bad, because loses the orchestrator and sub-agent pattern

### Allowed with a maximum depth of 1 (chosen)

* Good, because controlled delegation
* Bad, because one more case to test; cost of two agents

### Unrestricted

* Good, because no work
* Bad, because unbounded recursion and cost

### Remove `ankor task`

* Good, because removes the problem
* Bad, because loses the central feature

### Forbidden, with proposals written to a file

* Good, because the person decides
* Bad, because more work

## More information

* Decision 19 in the decision plan ([roadmap](../../roadmap.md)).
