---
status: proposed
date: 2026-11-23
---

# ADR-0016: Steps of `harness new`

## Context and problem statement

After writing the files, several steps are possible: git, hooks, Docker image, remote repository and verification.

## Decision drivers

* project ready to work on
* green baseline
* no lost work on failure

## Considered options

* Files only
* Plus `git init` and an initial commit
* Plus hooks and Docker image
* Plus optional GitHub repository
* Plus a final `harness check`

## Decision outcome

Chosen option: "Plus a final `harness check`", because an agent can only judge its own work if the starting point is verifiably green.

Files → `git init` and initial commit (recording the harness version) → `pre-commit install` → `docker build` → optional `--github` (create repository, push, protect `main`) → `harness check`. Each step can be disabled (`--no-git`, `--no-docker`, `--skip-check`). A failing optional step reports the manual fix and never deletes the project.

### Consequences

* Good, because green baseline before any change
* Bad, because branch protection on private repositories may require a paid plan

### Confirmation

The end-to-end test ends with a green `harness check`.

## Pros and cons of the options

### Files only

* Good, because simple
* Bad, because setup left half done

### Plus `git init` and an initial commit

* Good, because history from the start
* Bad, because no hooks or remote

### Plus hooks and Docker image

* Good, because ready to work
* Bad, because slow first run

### Plus optional GitHub repository

* Good, because end-to-end setup
* Bad, because requires `gh` and a login

### Plus a final `harness check` (chosen)

* Good, because proves template and environment work; green baseline; warms caches
* Bad, because slowest first run

## More information

* Decision 14 in the decision plan ([roadmap](../../roadmap.md)).
