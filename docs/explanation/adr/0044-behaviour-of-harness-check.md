---
status: accepted
date: 2026-11-24
---

# ADR-0044: Behaviour of harness check

## Context and problem statement

`check` has steps with dependencies; the agent corrects its work based on the errors of each run.

## Decision drivers

* all real errors at once
* one command for every use

## Considered options

* Stop at the first error
* Run everything
* Stop at the first error, ordered by cost
* Run independent steps; skip dependants of failed steps
* The above plus `--fast`, `--step` and `--json`

## Decision outcome

Chosen option: "The above plus `--fast`, `--step` and `--json`", because it reduces the agent's attempts and serves every use case.

All steps whose dependencies passed are run; dependants of a failed step are reported as `skipped`. Steps, their dependencies and whether they are fast are declared in `pack.yaml`. Modes: default (all steps), `--fast` (fast steps only, used by the pre-commit hook), `--step <name>`, and `--json` (status, duration and errors with file and line per step).

### Consequences

* Good, because per-step durations
* Bad, because each `pack.yaml` must declare correct dependencies

### Confirmation

Tests with simulated failing steps.

## Pros and cons of the options

### Stop at the first error

* Good, because fails fast
* Bad, because several attempts for independent errors

### Run everything

* Good, because full picture
* Bad, because cascading errors

### Stop at the first error, ordered by cost

* Good, because trivial errors in seconds
* Bad, because one error at a time

### Run independent steps; skip dependants of failed steps

* Good, because every real error
* Bad, because dependencies must be declared

### The above plus `--fast`, `--step` and `--json` (chosen)

* Good, because serves people, hooks, CI and the agent
* Bad, because more modes to test

## More information

* Decision 37 in the decision plan ([roadmap](../../roadmap.md)).
