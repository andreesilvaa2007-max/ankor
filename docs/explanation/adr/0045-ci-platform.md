---
status: proposed
date: 2026-11-24
---

# ADR-0045: CI platform

## Context and problem statement

The repository is hosted on GitHub, which also provides Dependabot, releases and GHCR.

## Decision drivers

* integration
* CI identical to local runs

## Considered options

* GitHub Actions
* GitLab CI
* Jenkins
* CircleCI or others
* GitHub Actions with thin workflows

## Decision outcome

Chosen option: "GitHub Actions with thin workflows", because it integrates natively and keeps the logic in the harness, not in YAML.

GitHub Actions. Workflows only prepare the environment (checkout, uv, Docker) and call harness commands.

### Consequences

* Bad, because limited minutes for private repositories

### Confirmation

Workflows contain no verification logic of their own.

## Pros and cons of the options

### GitHub Actions

* Good, because integrated; covered in class
* Bad, because GitHub dependency

### GitLab CI

* Good, because powerful
* Bad, because change of platform

### Jenkins

* Good, because classic, self-hosted
* Bad, because server to maintain

### CircleCI or others

* Good, because fast
* Bad, because external account without advantages

### GitHub Actions with thin workflows (chosen)

* Good, because CI runs exactly what runs locally; easy to migrate

## More information

* Decision 38a in the decision plan ([roadmap](../../roadmap.md)).
