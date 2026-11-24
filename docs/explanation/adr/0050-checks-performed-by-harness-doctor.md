---
status: accepted
date: 2026-11-24
---

# ADR-0050: Checks performed by harness doctor

## Context and problem statement

`doctor` diagnoses the environment and the project. The harness works without an agent, except for `task` and `--describe`.

## Decision drivers

* complete diagnosis
* extensible
* agent is optional

## Considered options

* System only
* System, project and Git
* Every group
* Plus `--fix`
* Every group, pack-specific checks and `--json`

## Decision outcome

Chosen option: "Every group, pack-specific checks and `--json`", because it gives a complete, extensible diagnosis; a missing agent is a warning, not a failure.

Checks cover the system (Docker installed and running, Compose, git, uv, `gh` if used), the project (valid `.harness.yaml`, pack, harness version, image built), Git (repository, hooks, remote, pending changes), the agent and resources (disk, memory). Each failure suggests a fix. Packs can declare additional checks. A missing agent produces a warning that `harness task` and `--describe` are unavailable. `--fix` (safe, non-destructive fixes only) is an optional extension.

### Consequences

* Good, because every failure comes with a suggested fix
* Bad, because `--fix` is an optional extension

### Confirmation

Tests with simulated environments (Docker stopped, hooks missing).

## Pros and cons of the options

### System only

* Good, because covers the common case
* Bad, because project, Git and agent left out

### System, project and Git

* Good, because almost everything
* Bad, because agent left out

### Every group

* Good, because complete
* Bad, because more checks

### Plus `--fix`

* Good, because fixes what is safe
* Bad, because risk of incorrect fixes

### Every group, pack-specific checks and `--json` (chosen)

* Good, because extensible; the agent can diagnose itself
* Bad, because one more field in `pack.yaml`

## More information

* Decision 42 in the decision plan ([roadmap](../../roadmap.md)).
