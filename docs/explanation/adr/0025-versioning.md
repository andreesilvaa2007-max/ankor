---
status: proposed
date: 2026-11-23
---

# ADR-0025: Versioning

## Context and problem statement

Releases are tags on `main`; the meaning of the numbers must be defined.

## Decision drivers

* communicate upgrade risk
* trace which harness version generated each project

## Considered options

* SemVer
* CalVer
* Plain incrementing number
* Automatically computed SemVer
* SemVer plus the harness version recorded in each project

## Decision outcome

Chosen option: "SemVer plus the harness version recorded in each project", because the number communicates risk and each project records which harness generated it.

Versions follow SemVer (`vMAJOR.MINOR.PATCH`; `0.x` means under development). `.harness.yaml` records `harness_version`, and `harness doctor` warns when the installed harness differs.

### Consequences

* Good, because `fix` → PATCH, `feat` → MINOR, breaking change → MAJOR

### Confirmation

`harness doctor` compares versions.

## Pros and cons of the options

### SemVer

* Good, because standard; the number signals the kind of change
* Bad, because requires discipline

### CalVer

* Good, because shows when it was released
* Bad, because does not signal compatibility

### Plain incrementing number

* Good, because simple
* Bad, because communicates nothing

### Automatically computed SemVer

* Good, because no human error
* Bad, because one more tool

### SemVer plus the harness version recorded in each project (chosen)

* Good, because traces the generator of each project; warning in `doctor`

## More information

* Decision 22 in the decision plan ([roadmap](../../roadmap.md)).
