---
status: accepted
date: 2026-11-24
---

# ADR-0037: Mutation testing

## Context and problem statement

Mutation testing (PIT) checks whether tests detect small changes to the code, but it is slow.

## Decision drivers

* implementation time
* fast `check`

## Considered options

* Not used
* Optional PIT
* PIT in `check`
* PIT only in pull request CI
* Incremental PIT with a configurable threshold

## Decision outcome

Chosen option: "Not used", because it saves implementation time and keeps `check` fast.

Mutation testing is not used.

### Consequences

* Bad, because documented limitation; next step would be incremental PIT in pull request CI

### Confirmation

Not applicable.

## Pros and cons of the options

### Not used (chosen)

* Good, because no time cost
* Bad, because tests without assertions go undetected

### Optional PIT

* Good, because available
* Bad, because nobody runs it

### PIT in `check`

* Good, because maximum protection
* Bad, because slow `check`, also for the agent

### PIT only in pull request CI

* Good, because fast local loop
* Bad, because local and CI results differ

### Incremental PIT with a configurable threshold

* Good, because fast and consistent
* Bad, because more configuration

## More information

* Decision 32 in the decision plan ([roadmap](../../roadmap.md)).
