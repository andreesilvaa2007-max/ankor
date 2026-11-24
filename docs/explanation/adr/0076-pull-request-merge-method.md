---
status: accepted
date: 2026-11-24
---

# ADR-0076: Pull request merge method

## Context and problem statement

Code enters `main` through pull requests, each grouping several commits of one feature for review, with CI running before the merge. Documentation may be pushed directly. GitHub offers three ways to merge a pull request, each producing a different history.

## Decision drivers

* keep individual commits
* show feature boundaries in the history
* history readable from the submitted archive

## Considered options

* Merge commit
* Squash and merge
* Rebase and merge

## Decision outcome

Chosen option: "Merge commit", because it preserves the granular commits and makes each feature visible as a unit in the history.

Pull requests are merged with a merge commit. Code always enters `main` through a pull request with green CI; documentation-only changes may be pushed directly.

### Consequences

* Good, because every feature is identifiable in `git log --graph`
* Bad, because non-linear history

### Confirmation

The repository settings allow merge commits; merged pull requests appear as merge commits on `main`.

## Pros and cons of the options

### Merge commit (chosen)

* Good, because keeps every commit and marks where each feature starts and ends
* Bad, because non-linear history with merge commits

### Squash and merge

* Good, because one clean commit per feature on `main`
* Bad, because individual commits are lost

### Rebase and merge

* Good, because keeps individual commits; linear history
* Bad, because feature boundaries are not visible in the history

## More information

* Decision 24a in the decision plan ([roadmap](../../roadmap.md)).
* Branch protection rules (decision 24) are decided separately.
