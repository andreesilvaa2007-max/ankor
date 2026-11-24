---
status: accepted
date: 2026-11-23
---

# ADR-0006: Installation and dependency management

## Context and problem statement

The harness is a Python tool that must install without conflicting with other packages, and development needs reproducible versions.

## Decision drivers

* isolated installation
* reproducibility through a lockfile
* one tool for everything

## Considered options

* Manual venv and pip
* pipx
* uv
* Install script (`curl | bash`)
* Docker image of the harness

## Decision outcome

Chosen option: "uv", because it handles installation and development with one tool and makes builds reproducible through `uv.lock`.

Users install with `uv tool install`. Development uses `uv sync`, `uv run` and the committed `uv.lock`; `.venv/` is not committed.

### Consequences

* Good, because identical environments for the team and CI
* Bad, because uv must be installed

### Confirmation

CI installs dependencies with `uv sync` from the lockfile.

## Pros and cons of the options

### Manual venv and pip

* Good, because baseline method
* Bad, because the command is only available with the venv active

### pipx

* Good, because standard for Python tools, isolated
* Bad, because does not manage development dependencies or a lockfile

### uv (chosen)

* Good, because installs tools and manages Python versions, virtual environments, dependencies and `uv.lock`
* Good, because very fast
* Bad, because one more tool to install
* Bad, because relatively new

### Install script (`curl | bash`)

* Good, because a single command for users
* Bad, because running remote code unseen is poor security practice

### Docker image of the harness

* Good, because no Python needed
* Bad, because the harness starts containers, so Docker inside Docker

## More information

* Decision 5 in the decision plan ([roadmap](../../roadmap.md)).
