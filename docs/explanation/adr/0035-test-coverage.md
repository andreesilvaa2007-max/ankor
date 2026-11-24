---
status: accepted
date: 2026-11-24
---

# ADR-0035: Test coverage

## Context and problem statement

Coverage shows what is not tested; branch coverage is stricter than line coverage. Coverage does not prove test quality.

## Decision drivers

* detect untested paths
* per-project configuration with a single source of truth

## Considered options

* Report only
* 80% line coverage
* 80% lines and 70% branches
* The above, configurable in `.harness.yaml`
* No decrease relative to `main`

## Decision outcome

Chosen option: "The above, configurable in `.harness.yaml`", because it catches untested branches and keeps the configuration in the project.

JaCoCo enforces the thresholds; `harness check` fails below 80% line or 70% branch coverage. Values live in `.harness.yaml`; `pom.xml` uses the properties `${coverage.lines}` and `${coverage.branches}` (with the same defaults) and `harness check` passes the configured values with `-D`.

### Consequences

* Good, because `./mvnw verify` still works without the harness
* Bad, because coverage does not measure assertion quality

### Confirmation

`harness check` fails below the thresholds.

## Pros and cons of the options

### Report only

* Good, because visibility
* Bad, because does not block

### 80% line coverage

* Good, because common threshold
* Bad, because ignores branches

### 80% lines and 70% branches

* Good, because stricter
* Bad, because more tests needed

### The above, configurable in `.harness.yaml` (chosen)

* Good, because single source, per project

### No decrease relative to `main`

* Good, because suits legacy projects
* Bad, because values must be stored and compared

## More information

* Decision 31 in the decision plan ([roadmap](../../roadmap.md)).
