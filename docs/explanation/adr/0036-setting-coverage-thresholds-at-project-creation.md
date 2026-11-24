---
status: accepted
date: 2026-11-24
---

# ADR-0036: Setting coverage thresholds at project creation

## Context and problem statement

Thresholds live in `.harness.yaml`; how they are chosen at creation time must be decided.

## Decision drivers

* thresholds visible to the creator
* simple defaults

## Considered options

* Pack defaults only
* Options on `harness new`
* Options plus an interactive prompt
* Pack defaults and `doctor` shows where to change them
* Options and `doctor`

## Decision outcome

Chosen option: "Options plus an interactive prompt", because it makes the thresholds visible without forcing a choice.

Defaults come from `pack.yaml` (80% lines, 70% branches). `harness new` accepts `--coverage-lines N` and `--coverage-branches N`; in interactive mode it prompts with the default in brackets, so Enter accepts it. The result is written to `.harness.yaml`.

### Consequences

* Neutral, because the decision has no significant side effects.

### Confirmation

Tests cover the options and `--no-input`.

## Pros and cons of the options

### Pack defaults only

* Good, because simple
* Bad, because not visible

### Options on `harness new`

* Good, because chosen at creation
* Bad, because more options

### Options plus an interactive prompt (chosen)

* Good, because creators learn the thresholds exist; Enter accepts the default
* Bad, because two more prompts

### Pack defaults and `doctor` shows where to change them

* Good, because simple `new`
* Bad, because depends on running `doctor`

### Options and `doctor`

* Good, because flexible
* Bad, because more options

## More information

* Decision 31b in the decision plan ([roadmap](../../roadmap.md)).
