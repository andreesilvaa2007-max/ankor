---
status: proposed
date: 2026-11-24
---

# ADR-0026: Changelog

## Context and problem statement

`git log` serves developers; users need a per-release summary.

## Decision drivers

* never forgotten
* kept in the repository (and the submitted archive)

## Considered options

* None
* Hand-written (Keep a Changelog)
* Generated with git-cliff
* Automatic GitHub release notes
* Generated, written to `CHANGELOG.md` and used for the GitHub release

## Decision outcome

Chosen option: "Generated, written to `CHANGELOG.md` and used for the GitHub release", because it builds on Conventional Commits and lives both in the repository and in the release.

On each release, git-cliff generates the section for the new version from the commits since the previous tag, writes it to `CHANGELOG.md` and uses the same text for the GitHub release. This applies to the harness and to generated projects.

### Consequences

* Bad, because quality depends on commit messages

### Confirmation

The release workflow generates and publishes the changelog.

## Pros and cons of the options

### None

* Good, because no work
* Bad, because no summary for users

### Hand-written (Keep a Changelog)

* Good, because most readable
* Bad, because easily forgotten

### Generated with git-cliff

* Good, because never forgotten
* Bad, because one more tool

### Automatic GitHub release notes

* Good, because native
* Bad, because lives only on GitHub

### Generated, written to `CHANGELOG.md` and used for the GitHub release (chosen)

* Good, because one source, two destinations
* Bad, because extra release step

## More information

* Decision 23 in the decision plan ([roadmap](../../roadmap.md)).
