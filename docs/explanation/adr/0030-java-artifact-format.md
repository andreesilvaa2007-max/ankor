---
status: accepted
date: 2026-11-24
---

# ADR-0030: Java artifact format

## Context and problem statement

A plain `.jar` does not include dependencies; the artifact is published in each release.

## Decision drivers

* runs after download
* third-party licence notices preserved
* no conflicts

## Considered options

* Plain `.jar`
* `.jar` with `Main-Class`
* Fat jar
* `.jar` plus `lib/` in a ZIP
* Docker image on GHCR

## Decision outcome

Chosen option: "`.jar` plus `lib/` in a ZIP", because it separates own and third-party code and preserves each dependency's licence notices.

The build produces `notas-X.Y.Z.zip` containing `notas.jar` (manifest with `Main-Class` and `Class-Path: lib/…`) and a `lib/` folder with the unchanged dependency jars.

### Consequences

* Good, because no dependency conflicts
* Bad, because one extra step for users

### Confirmation

The release ZIP runs after unzipping.

## Pros and cons of the options

### Plain `.jar`

* Good, because small
* Bad, because does not run with dependencies

### `.jar` with `Main-Class`

* Good, because `java -jar` works
* Bad, because fails with dependencies

### Fat jar

* Good, because one file that always runs
* Bad, because possible conflicts; licence notices must be merged

### `.jar` plus `lib/` in a ZIP (chosen)

* Good, because clear separation; licences intact; how Maven itself is distributed
* Bad, because must be unzipped before running

### Docker image on GHCR

* Good, because no Java needed
* Bad, because large image for a small program

## More information

* Decision 28 in the decision plan ([roadmap](../../roadmap.md)).
