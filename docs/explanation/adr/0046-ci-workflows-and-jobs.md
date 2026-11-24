---
status: proposed
date: 2026-11-24
---

# ADR-0046: CI workflows and jobs

## Context and problem statement

Several decisions require CI checks: Python version matrix, tests, weekly dependency run, analysis profiles, commit messages and releases.

## Decision drivers

* clear responsibilities
* no duplication
* save CI minutes

## Considered options

* Three workflows
* One workflow with conditions
* Three workflows and a composite action
* Plus `concurrency`
* Plus equivalent templates in generated projects

## Decision outcome

Chosen option: "Plus equivalent templates in generated projects", because it is clearly organised, avoids duplication and is consistent across projects.

`ci.yml` (pull requests and pushes to `main`: ruff, mypy, pytest on Python 3.12 and 3.13, end-to-end with `recommended`, commit message validation); `weekly.yml` (scheduled and manual: latest and lowest dependencies, end-to-end for all profiles); `release.yml` (tags `v*`). Shared steps live in `.github/actions/setup/`; `concurrency` cancels superseded runs. Generated projects get templates with the same structure.

### Consequences

* Neutral, because the decision has no significant side effects.

### Confirmation

The workflows exist and pass.

## Pros and cons of the options

### Three workflows

* Good, because clear
* Bad, because repeated steps

### One workflow with conditions

* Good, because single file
* Bad, because confusing

### Three workflows and a composite action

* Good, because no duplication
* Bad, because one more concept

### Plus `concurrency`

* Good, because saves minutes

### Plus equivalent templates in generated projects (chosen)

* Good, because consistency between harness and projects
* Bad, because more templates

## More information

* Decision 38b in the decision plan ([roadmap](../../roadmap.md)).
