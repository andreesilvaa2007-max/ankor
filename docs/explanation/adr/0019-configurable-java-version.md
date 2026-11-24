---
status: proposed
date: 2026-11-23
---

# ADR-0019: Configurable Java version

## Context and problem statement

The template uses Java 21 (LTS). It could allow choosing another version at creation time.

## Decision drivers

* testability
* simplicity

## Considered options

* `--java` with a tested, closed list
* Free-form `--java`
* No option; Java 21 is fixed

## Decision outcome

Chosen option: "No option; Java 21 is fixed", because each additional version would have to be tested and some tools may not support it.

The Java pack always uses Java 21. Projects that need another version edit their own `Dockerfile` and `pom.xml`.

### Consequences

* Good, because fewer combinations
* Bad, because documented limitation

### Confirmation

Not applicable.

## Pros and cons of the options

### `--java` with a tested, closed list

* Good, because parameterised template
* Bad, because each version must be tested

### Free-form `--java`

* Good, because maximum flexibility
* Bad, because untested versions; incompatible tools

### No option; Java 21 is fixed (chosen)

* Good, because a single case to test
* Bad, because other versions require editing the project

## More information

* Decision 16b in the decision plan ([roadmap](../../roadmap.md)).
