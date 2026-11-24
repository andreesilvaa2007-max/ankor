---
status: accepted
date: 2026-11-24
---

# ADR-0043: Pre-commit hooks

## Context and problem statement

Slow hooks lead to `--no-verify`; Java tools run inside the container.

## Decision drivers

* fast commits
* nothing leaves the machine unverified
* keep secrets out of history

## Considered options

* Fast checks only
* Plus `check` on pre-push
* Full `check` on every commit
* Plus gitleaks
* The above, generated from the analysis profile

## Decision outcome

Chosen option: "The above, generated from the analysis profile", because commits stay fast, pushes are verified and secrets are blocked, consistently with the profile.

`pre-commit`: formatting, trailing whitespace, YAML validity, large files and gitleaks; `commit-msg`: Conventional Commits; `pre-push`: full `harness check`. `.pre-commit-config.yaml` is rendered from the active tools; tools that run in the container are invoked through the harness.

### Consequences

* Bad, because each push waits for a full `check`

### Confirmation

`harness doctor` reports whether hooks are installed.

## Pros and cons of the options

### Fast checks only

* Good, because seconds
* Bad, because tests only in CI

### Plus `check` on pre-push

* Good, because no red CI surprises
* Bad, because slower pushes

### Full `check` on every commit

* Good, because maximum assurance
* Bad, because leads to `--no-verify`

### Plus gitleaks

* Good, because blocks tokens
* Bad, because false positives

### The above, generated from the analysis profile (chosen)

* Good, because consistent with the active tools
* Bad, because more template logic

## More information

* Decision 36 in the decision plan ([roadmap](../../roadmap.md)).
