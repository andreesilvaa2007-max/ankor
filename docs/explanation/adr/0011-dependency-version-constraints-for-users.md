---
status: proposed
date: 2026-11-23
---

# ADR-0011: Dependency version constraints for users

## Context and problem statement

Dependencies can be declared with minimums, upper bounds or exact versions; `uv.lock` pins development versions.

## Decision drivers

* receive security fixes
* avoid new releases silently breaking the harness

## Considered options

* Minimum only
* Minimum and `<MAJOR` upper bound
* Exact versions
* Minimum plus a weekly CI run with latest and lowest versions
* Minimum, upper bound and weekly CI

## Decision outcome

Chosen option: "Minimum plus a weekly CI run with latest and lowest versions", because the minimum states compatibility, the lockfile states what was tested, and the weekly run verifies the claim.

`pyproject.toml` declares only minimum versions. A weekly workflow tests with the latest (`uv sync --upgrade`) and the lowest (`--resolution lowest-direct`) allowed versions.

### Consequences

* Good, because regressions are detected before users hit them
* Bad, because a release can break the harness between weekly runs

### Confirmation

The weekly workflow exists and passes.

## Pros and cons of the options

### Minimum only

* Good, because community standard
* Bad, because a new release may break silently

### Minimum and `<MAJOR` upper bound

* Good, because avoids incompatible changes
* Bad, because bounds block releases that would work

### Exact versions

* Good, because users get what was tested
* Bad, because no security fixes until a new release

### Minimum plus a weekly CI run with latest and lowest versions (chosen)

* Good, because community standard with regular verification
* Bad, because one more workflow

### Minimum, upper bound and weekly CI

* Good, because maximum protection
* Bad, because the drawbacks of upper bounds

## More information

* Decision 10 in the decision plan ([roadmap](../../roadmap.md)).
