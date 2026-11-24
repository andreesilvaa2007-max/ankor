---
status: accepted
date: 2026-11-23
---

# ADR-0014: Interaction model of `harness new`

## Context and problem statement

`harness new` needs several choices and must serve both people and automation.

## Decision drivers

* friendly for beginners
* scriptable in CI
* traceable choices

## Considered options

* Arguments only
* Interactive only
* Hybrid
* Configuration file only
* Hybrid, recording choices in `.harness.yaml`

## Decision outcome

Chosen option: "Hybrid, recording choices in `.harness.yaml`", because it serves people and automation, and `.harness.yaml` is needed by the other commands anyway.

Arguments and options are accepted; missing values are prompted for unless `--no-input` is given. The final choices are written to `.harness.yaml` in the generated project.

### Consequences

* Good, because `--no-input` for CI
* Bad, because two code paths to test

### Confirmation

Tests cover runs with and without `--no-input`.

## Pros and cons of the options

### Arguments only

* Good, because good for scripts
* Bad, because users must read the help

### Interactive only

* Good, because friendly
* Bad, because cannot be automated

### Hybrid

* Good, because serves both
* Bad, because choices are not recorded

### Configuration file only

* Good, because reproducible
* Bad, because inconvenient day to day

### Hybrid, recording choices in `.harness.yaml` (chosen)

* Good, because records how the project was created; other commands know the pack
* Bad, because one more file

## More information

* Decision 12 in the decision plan ([roadmap](../../roadmap.md)).
