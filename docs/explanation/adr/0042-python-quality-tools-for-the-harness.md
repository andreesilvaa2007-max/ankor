---
status: accepted
date: 2026-11-24
---

# ADR-0042: Python quality tools for the harness

## Context and problem statement

The harness code runs external commands and reads YAML.

## Decision drivers

* check type hints
* address concrete security risks

## Considered options

* ruff only
* ruff and mypy
* ruff and pyright
* ruff and strict mypy
* ruff with security rules (`S`) and mypy

## Decision outcome

Chosen option: "ruff with security rules (`S`) and mypy", because it covers types and the specific risks of `subprocess` and YAML.

ruff for linting and formatting, including the `S` (bandit-equivalent) rules, and mypy with the Pydantic plugin, configured in `pyproject.toml`.

### Consequences

* Neutral, because the decision has no significant side effects.

### Confirmation

`ci.yml` runs ruff and mypy.

## Pros and cons of the options

### ruff only

* Good, because fast
* Bad, because no type checking

### ruff and mypy

* Good, because most common pair
* Bad, because type hints required

### ruff and pyright

* Good, because fast; matches VS Code
* Bad, because requires Node

### ruff and strict mypy

* Good, because maximum rigour
* Bad, because more work

### ruff with security rules (`S`) and mypy (chosen)

* Good, because types and security without an extra tool
* Bad, because flagged `subprocess` calls must be justified

## More information

* Decision 35 in the decision plan ([roadmap](../../roadmap.md)).
