---
status: accepted
date: 2026-11-23
---

# ADR-0024: Commit messages

## Context and problem statement

Commit messages are the most visible part of traceability, including commits made by the agent.

## Decision drivers

* filterable history
* link to versioning
* identify agent work

## Considered options

* Free form
* Documented rules only
* Enforced Conventional Commits
* Plus automatic changelog and version
* Plus agent trailers

## Decision outcome

Chosen options: "Enforced Conventional Commits", "Plus agent trailers", because it gives a filterable history tied to SemVer and records responsibility for agent work.

Commits follow Conventional Commits, enforced by a `commit-msg` hook and in CI. Commits made by `harness task` include the trailers `Harness-Task: <description>` and `Agent: <agent>`.

### Consequences

* Good, because agent work is identifiable in history

### Confirmation

The `commit-msg` hook and a CI job validate messages.

## Pros and cons of the options

### Free form

* Good, because no effort
* Bad, because useless history

### Documented rules only

* Good, because readable
* Bad, because not enforced

### Enforced Conventional Commits (chosen)

* Good, because filterable; maps to SemVer
* Bad, because the hook is occasionally annoying

### Plus automatic changelog and version

* Good, because maximum automation
* Bad, because one more tool (decided separately)

### Plus agent trailers (chosen)

* Good, because records what agents did and why

## More information

* Decision 21 in the decision plan ([roadmap](../../roadmap.md)).
* Trailers apply only to commits created by `harness task`.
