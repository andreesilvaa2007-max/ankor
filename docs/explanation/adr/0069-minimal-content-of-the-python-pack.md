---
status: superseded by ADR-0082
date: 2026-11-24
---

# ADR-0069: Minimal content of the Python pack

## Context and problem statement

The Python pack demonstrates that the architecture supports other languages and is intentionally minimal ([ADR-0001](0001-languages-of-generated-projects.md)). It must follow the same pack contract and support the end-to-end test ([ADR-0038](0038-testing-the-harness-itself.md)).

## Decision drivers

* prove the pack contract is generic
* support the full flow (`new`, `check`, `task`)
* keep the scope small

## Considered options

* uv and pytest
* Plus ruff and coverage
* Plus mypy
* Plus container, Compose and devcontainer
* Plus analysis profiles, CI and release

## Decision outcome

Chosen option: "Plus container, Compose and devcontainer", because it is the smallest pack that supports the complete flow and the end-to-end test while showing the contract is language-independent.

The Python pack generates a uv project (`pyproject.toml`, sample module and test). Its `check` steps are ruff (format and lint), pytest and coverage with `pytest-cov`, using `coverage.lines` and `coverage.branches` from `.ankor.yaml`. It includes a `Dockerfile` (Python, uv and the agent), `compose.yaml` and `.devcontainer/` with the same structure as the Java pack. It has no analysis profiles, CI or release workflow of its own.

### Consequences

* Good, because the end-to-end test covers two languages
* Bad, because no CI or release templates for Python projects (documented limitation)

### Confirmation

The end-to-end test generates a Python project and runs `ankor check`.

## Pros and cons of the options

### uv and pytest

* Good, because the minimum that works with another language
* Bad, because `check` does far less than for Java

### Plus ruff and coverage

* Good, because same kinds of steps as Java
* Bad, because slightly more template

### Plus mypy

* Good, because type checking equivalent
* Bad, because more configuration for an example pack

### Plus container, Compose and devcontainer (chosen)

* Good, because the whole flow works in another language; required by the end-to-end test
* Bad, because one more Dockerfile to maintain

### Plus analysis profiles, CI and release

* Good, because parity with Java
* Bad, because no longer minimal; much larger scope

## More information

* Decision 54 in the decision plan ([roadmap](../../roadmap.md)).
