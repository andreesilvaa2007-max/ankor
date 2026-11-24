---
status: accepted
date: 2026-11-23
---

# ADR-0007: Python version

## Context and problem statement

The supported Python version must be declared for users, and the version used for development and CI must be pinned.

## Decision drivers

* flexibility for users
* reproducibility for developers

## Considered options

* `>=3.10`
* `>=3.12`
* `>=3.13`
* Exact version for everyone
* Minimum `>=3.12` plus an exact version in `.python-version`

## Decision outcome

Chosen option: "Minimum `>=3.12` plus an exact version in `.python-version`", because it distinguishes what is compatible from what was tested.

`pyproject.toml` declares `requires-python = ">=3.12"`; `.python-version` pins the exact interpreter for development and CI.

### Consequences

* Good, because same interpreter for the team and CI
* Bad, because the compatibility claim must be tested

### Confirmation

CI runs the test suite on several Python versions.

## Pros and cons of the options

### `>=3.10`

* Good, because works on older systems
* Bad, because misses recent language features and error messages

### `>=3.12`

* Good, because modern and stable
* Bad, because no exact development version

### `>=3.13`

* Good, because most recent
* Bad, because some libraries lag behind

### Exact version for everyone

* Good, because maximum reproducibility
* Bad, because blocks users on another patch release

### Minimum `>=3.12` plus an exact version in `.python-version` (chosen)

* Good, because separates compatibility (users) from the exact environment (developers and CI)
* Bad, because two places to explain

## More information

* Decision 6 in the decision plan ([roadmap](../../roadmap.md)).
