---
status: accepted
date: 2026-11-23
---

# ADR-0021: Branching model

## Context and problem statement

The development process must be traceable for the team and for the agent.

## Decision drivers

* traceability
* fit with continuous delivery through tags
* fit with the agent's workflow

## Considered options

* Pure trunk-based development
* GitHub Flow
* Git Flow
* GitLab Flow
* Forking workflow
* GitHub Flow with occasional `release/` branches

## Decision outcome

Chosen option: "GitHub Flow", because it fits continuous delivery through tags and the agent's branch-to-pull-request flow.

`main` is always working. Work happens on short-lived typed branches (`feat/`, `fix/`, `docs/`, `agent/`…) and enters `main` through pull requests with green CI and review. Releases are tags on `main`.

### Consequences

* Good, because few branch types

### Confirmation

Pull requests run CI; branch protection rules are still to be decided.

## Pros and cons of the options

### Pure trunk-based development

* Good, because simplest
* Bad, because no review

### GitHub Flow (chosen)

* Good, because `main` always works; pull requests with CI and review; tags for releases
* Bad, because no place to stabilise releases in parallel

### Git Flow

* Good, because structured for several maintained versions
* Bad, because heavy; discouraged for continuous delivery; double merges

### GitLab Flow

* Good, because good with several environments
* Bad, because the project has no environments

### Forking workflow

* Good, because open-source model
* Bad, because unnecessary within a team

### GitHub Flow with occasional `release/` branches

* Good, because flexible
* Bad, because complexity without current need

## More information

* Decision 18 in the decision plan ([roadmap](../../roadmap.md)).
