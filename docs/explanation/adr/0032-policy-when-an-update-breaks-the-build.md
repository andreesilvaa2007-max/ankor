---
status: accepted
date: 2026-11-24
---

# ADR-0032: Policy when an update breaks the build

## Context and problem statement

CI stops a breaking update from reaching `main`, but the problem still has to be resolved.

## Decision drivers

* clear process
* use the agent where it helps
* nothing forgotten

## Considered options

* A person fixes it in the pull request
* Ignore the version and open an issue
* The agent fixes it (`harness task --branch`)
* Split grouped pull requests
* Combined, staged policy

## Decision outcome

Chosen option: "Combined, staged policy", because it gives people and agents a clear process and keeps a person at the end.

1. Split a failing grouped update to find the culprit. 2. Try the agent with `harness task "<problem>" --branch <Dependabot branch>`. 3. Otherwise, a person fixes it in the pull request using the dependency's changelog or migration guide. 4. As a last resort, `@dependabot ignore …` and open an issue. The policy is written in `CONTRIBUTING.md` and `AGENTS.md`.

### Consequences

* Bad, because `harness task` needs a `--branch` option

### Confirmation

The policy is present in `CONTRIBUTING.md` and `AGENTS.md`.

## Pros and cons of the options

### A person fixes it in the pull request

* Good, because everything in one pull request
* Bad, because depends on available time

### Ignore the version and open an issue

* Good, because does not block
* Bad, because dependency stays outdated

### The agent fixes it (`harness task --branch`)

* Good, because good use of the agent for migrations
* Bad, because may fail on complex migrations

### Split grouped pull requests

* Good, because finds the culprit
* Bad, because diagnosis only

### Combined, staged policy (chosen)

* Good, because split → agent → person → ignore and open an issue
* Bad, because several steps to document

## More information

* Decision 29b in the decision plan ([roadmap](../../roadmap.md)).
