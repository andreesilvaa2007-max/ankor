---
status: proposed
date: 2026-11-23
---

# ADR-0018: Base image

## Context and problem statement

Each project's `Dockerfile` starts from a base image and adds the tools the agent needs.

## Decision drivers

* every line explainable
* Maven version pinned in the project
* non-root user

## Considered options

* `maven:3.9-eclipse-temurin-21`
* `eclipse-temurin:21-jdk` with the Maven Wrapper
* `mcr.microsoft.com/devcontainers/java:21`
* `ubuntu:24.04` with everything installed
* `eclipse-temurin:21-jdk`, Maven Wrapper and our own additions

## Decision outcome

Chosen option: "`eclipse-temurin:21-jdk`, Maven Wrapper and our own additions", because every line is explainable and the Maven Wrapper pins Maven in the project's Git history.

`FROM eclipse-temurin:21-jdk`, then git, Node.js and the agent CLI are installed and a non-root `dev` user is created. Maven comes from the project's Maven Wrapper. The `Dockerfile` is rendered per project from `Dockerfile.j2`.

### Consequences

* Good, because each project can adapt its own `Dockerfile`

### Confirmation

The image is built in the end-to-end test.

## Pros and cons of the options

### `maven:3.9-eclipse-temurin-21`

* Good, because ready to use
* Bad, because lacks the agent's tools

### `eclipse-temurin:21-jdk` with the Maven Wrapper

* Good, because Maven version pinned in the project
* Bad, because lacks the agent's tools

### `mcr.microsoft.com/devcontainers/java:21`

* Good, because built for devcontainers
* Bad, because large; third-party image

### `ubuntu:24.04` with everything installed

* Good, because full control
* Bad, because more work; distribution package versions

### `eclipse-temurin:21-jdk`, Maven Wrapper and our own additions (chosen)

* Good, because official and small; git, Node, the agent and a non-root user added explicitly
* Bad, because slightly more work

## More information

* Decision 16 in the decision plan ([roadmap](../../roadmap.md)).
