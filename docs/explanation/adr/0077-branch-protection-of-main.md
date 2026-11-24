---
status: accepted
date: 2026-11-24
---

# ADR-0077: Branch protection of main

## Context and problem statement

The repository is private and owned by an administrator account with GitHub Pro, so branch protection is available. Code enters `main` through pull requests merged with a merge commit ([ADR-0076](0076-pull-request-merge-method.md)), while documentation may be pushed directly. GitHub only allows bypassing protection rules for administrators.

## Decision drivers

* real review of every change by the other team member
* `main` always green
* no history rewrites on `main`
* a way to push documentation directly

## Considered options

* No protection, team agreement only
* Pull request and green CI
* Pull request, one approval, green CI, no force push
* The above, with an administrator bypass
* Light protection now, full protection from v0.1.0

## Decision outcome

Chosen option: "The above, with an administrator bypass", because it enforces a real review process while keeping an escape hatch for documentation and emergencies.

`main` requires a pull request with one approving review from the other team member and a green CI run; force pushes and deletion of `main` are blocked. Administrators may bypass the rules, which is how documentation-only changes are pushed directly. The independent CI job is added as a required status check once it exists on `main`.

### Consequences

* Good, because every code change is reviewed and verified before reaching `main`
* Bad, because only administrators can bypass the rules, so the process is asymmetric

### Confirmation

The branch protection settings of the repository match this ADR.

## Pros and cons of the options

### No protection, team agreement only

* Good, because no friction
* Bad, because nothing prevents an accidental direct push of code

### Pull request and green CI

* Good, because nothing enters without CI
* Bad, because review not guaranteed

### Pull request, one approval, green CI, no force push

* Good, because full review process
* Bad, because documentation also needs pull requests

### The above, with an administrator bypass (chosen)

* Good, because full review process with an escape hatch
* Bad, because asymmetric: only administrators can bypass

### Light protection now, full protection from v0.1.0

* Good, because no friction early on
* Bad, because the switch must be remembered

## More information

* Decision 24 in the decision plan ([roadmap](../../roadmap.md)).
* Merge method: [ADR-0076](0076-pull-request-merge-method.md).
