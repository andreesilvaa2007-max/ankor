---
status: proposed
date: 2026-11-23
---

# ADR-0020: Docker Compose

## Context and problem statement

The Dockerfile defines what is inside the image (build time). The run configuration (mounted folders, volumes, limits) can live in the harness code or in a project `compose.yaml`.

## Decision drivers

* run configuration visible and versioned in the project
* usable without the harness
* prepare for a web template

## Considered options

* Dockerfile only, `docker run` built in the harness code
* `compose.yaml` per project
* Compose only in the web template
* Compose per project, with a database service in the web template

## Decision outcome

Chosen option: "Compose per project, with a database service in the web template", because the run configuration is declared in the project, consistent with the other decisions.

Each project has a `compose.yaml` with an `app` service built from the `Dockerfile`, the project folder mounted, a Maven cache volume and resource limits. The harness runs `docker compose run --rm app …`, and the devcontainer uses the same Compose file.

### Consequences

* Good, because `docker compose run --rm app ./mvnw verify` works without the harness

### Confirmation

Every command that runs in the container uses `docker compose`.

## Pros and cons of the options

### Dockerfile only, `docker run` built in the harness code

* Good, because one file fewer
* Bad, because configuration hidden in harness code

### `compose.yaml` per project

* Good, because visible configuration
* Bad, because one more concept

### Compose only in the web template

* Good, because used where it adds most
* Bad, because two different models

### Compose per project, with a database service in the web template (chosen)

* Good, because consistent: every project works the same way
* Bad, because one service can look excessive

## More information

* Decision 17 in the decision plan ([roadmap](../../roadmap.md)).
