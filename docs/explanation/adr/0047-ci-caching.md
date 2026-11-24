---
status: accepted
date: 2026-11-24
---

# ADR-0047: CI caching

## Context and problem statement

Every CI run starts on an empty machine.

## Decision drivers

* time
* CI minutes

## Considered options

* No cache
* uv only
* uv and Maven
* uv, Maven and Docker layers
* Plus a prebuilt base image on GHCR

## Decision outcome

Chosen option: "uv, Maven and Docker layers", because the heavy steps are not repeated when nothing changed.

`setup-uv` with `enable-cache` (keyed on `uv.lock`); `~/.m2` cached with a key derived from the `pom.xml` hash and mounted into the container through an environment variable in `compose.yaml`; Docker layers cached with `docker buildx` (`cache-from`/`cache-to: type=gha`).

### Consequences

* Good, because hash-based keys invalidate stale caches
* Bad, because 10 GB cache limit per repository

### Confirmation

CI duration with and without cache is compared.

## Pros and cons of the options

### No cache

* Good, because clean runs
* Bad, because slow

### uv only

* Good, because one line
* Bad, because Docker and Maven uncached

### uv and Maven

* Good, because largest end-to-end gain
* Bad, because `compose.yaml` must be adapted

### uv, Maven and Docker layers (chosen)

* Good, because everything cached
* Bad, because more configuration

### Plus a prebuilt base image on GHCR

* Good, because fastest
* Bad, because extra process

## More information

* Decision 39 in the decision plan ([roadmap](../../roadmap.md)).
