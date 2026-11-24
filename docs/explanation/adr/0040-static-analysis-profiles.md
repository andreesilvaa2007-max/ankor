---
status: proposed
date: 2026-11-24
---

# ADR-0040: Static analysis profiles

## Context and problem statement

With every tool available, a default and a simple way to choose are needed.

## Decision drivers

* simple for people unfamiliar with the tools
* few combinations to test

## Considered options

* Minimum set by default
* Everything by default
* Nothing by default
* Profiles (`basic`, `recommended`, `strict`) with `recommended` as default
* Minimum set, `doctor` lists the rest

## Decision outcome

Chosen option: "Profiles (`basic`, `recommended`, `strict`) with `recommended` as default", because it simplifies choosing and testing; `recommended` balances rigour and speed.

`--analysis-profile basic|recommended|strict`: `basic` = Spotless and Error Prone with NullAway; `recommended` = `basic` plus Checkstyle and SpotBugs; `strict` = `recommended` plus Checker Framework and LiquidJava. The default is `recommended`. `--analysis a,b,c` selects individual tools. Profiles are defined in `pack.yaml`.

### Consequences

* Bad, because the default profile combines Spotless and Checkstyle, which must not conflict

### Confirmation

The profile is recorded in `.harness.yaml`.

## Pros and cons of the options

### Minimum set by default

* Good, because fast
* Bad, because extra tools stay invisible

### Everything by default

* Good, because maximum rigour
* Bad, because slow and conflicting

### Nothing by default

* Good, because nothing imposed
* Bad, because defeats the purpose

### Profiles (`basic`, `recommended`, `strict`) with `recommended` as default (chosen)

* Good, because simple and flexible; three main combinations
* Bad, because one more concept

### Minimum set, `doctor` lists the rest

* Good, because visible
* Bad, because depends on `doctor`

## More information

* Decision 34b in the decision plan ([roadmap](../../roadmap.md)).
* Profile names were translated to English when the documentation moved to English (originally `basico`, `recomendado`, `rigoroso`); confirmed by [ADR-0067](0067-language-of-cli-messages-values-and-source-code.md).
