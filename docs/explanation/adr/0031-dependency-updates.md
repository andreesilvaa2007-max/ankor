---
status: accepted
date: 2026-11-24
---

# ADR-0031: Dependency updates

## Context and problem statement

Outdated dependencies accumulate bugs and known vulnerabilities; updates should be proposed traceably.

## Decision drivers

* cover the whole supply chain
* low noise

## Considered options

* Manual
* Dependabot
* Renovate
* Grouped Dependabot
* Grouped Dependabot for the harness and generated projects, including Actions and Docker

## Decision outcome

Chosen option: "Grouped Dependabot for the harness and generated projects, including Actions and Docker", because it covers the whole supply chain with a native tool.

`.github/dependabot.yml` in this repository and in every generated project watches Maven, uv/pip, GitHub Actions and the Docker base image. Patch and minor updates are grouped weekly; major updates come separately. GitHub security alerts are enabled.

### Consequences

* Good, because security alerts enabled
* Bad, because the safety of an update is only as good as the tests

### Confirmation

`dependabot.yml` is present and update pull requests run CI.

## Pros and cons of the options

### Manual

* Good, because no tools
* Bad, because forgotten

### Dependabot

* Good, because native to GitHub
* Bad, because many pull requests

### Renovate

* Good, because highly configurable
* Bad, because external app; excessive

### Grouped Dependabot

* Good, because less noise
* Bad, because finding the culprit in a grouped update

### Grouped Dependabot for the harness and generated projects, including Actions and Docker (chosen)

* Good, because covers libraries, actions and the base image
* Bad, because more pull requests

## More information

* Decision 29 in the decision plan ([roadmap](../../roadmap.md)).
