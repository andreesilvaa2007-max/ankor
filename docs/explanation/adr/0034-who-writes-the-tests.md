---
status: proposed
date: 2026-11-24
---

# ADR-0034: Who writes the tests

## Context and problem statement

An agent may "fix" a failing test by deleting or weakening it, turning `harness check` green while the defect remains.

## Decision drivers

* simplicity
* protection against weakened tests

## Considered options

* Whoever writes the code writes the tests
* TDD with roles (person writes tests, agent writes code)
* The agent may only add tests
* Plus an explicit `--allow-test-changes`
* Plus the same rule for people

## Decision outcome

Chosen option: "Whoever writes the code writes the tests", because it is the simplest option; automatic protection may be added later.

Whoever writes the code, person or agent, writes the tests. `AGENTS.md` and `CONTRIBUTING.md` state that new code requires new tests.

### Consequences

* Bad, because protection relies on human review (documented limitation)

### Confirmation

The rule is present in `AGENTS.md` and `CONTRIBUTING.md`.

## Pros and cons of the options

### Whoever writes the code writes the tests (chosen)

* Good, because simple; common practice
* Bad, because no automatic protection

### TDD with roles (person writes tests, agent writes code)

* Good, because strong guarantee
* Bad, because more human work

### The agent may only add tests

* Good, because automatic protection
* Bad, because blocks legitimate changes

### Plus an explicit `--allow-test-changes`

* Good, because protection with an explicit exception
* Bad, because more logic

### Plus the same rule for people

* Good, because layered protection
* Bad, because warnings may become noise

## More information

* Decision 30b in the decision plan ([roadmap](../../roadmap.md)).
