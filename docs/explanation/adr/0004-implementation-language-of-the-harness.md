---
status: proposed
date: 2026-11-23
---

# ADR-0004: Implementation language of the harness

## Context and problem statement

The harness is a command-line tool that calls other tools (git, Docker, Maven) and orchestrates the agent loop.

## Decision drivers

* readable and robust orchestration logic
* testability
* team knowledge

## Considered options

* Bash
* Python
* Java (picocli)
* Makefile and Bash
* Bash and Python combined

## Decision outcome

Chosen option: "Python", because orchestrating the agent is where Bash is weakest, and comparable tools are written in Python.

The harness is written in Python. External tools are invoked through `subprocess` with explicit error handling.

### Consequences

* Good, because clear error handling for external commands
* Bad, because requires an interpreter, provided through uv

### Confirmation

The harness test suite (pytest) runs in CI.

## Pros and cons of the options

### Bash

* Good, because no dependencies; natural for gluing commands
* Bad, because weak at structured data and error handling

### Python (chosen)

* Good, because readable, good error handling, testable with pytest
* Good, because conventional for similar tools (cookiecutter, copier, pre-commit)
* Bad, because requires a Python interpreter

### Java (picocli)

* Good, because the harness would follow the practices it enforces
* Bad, because a lot of code to call external commands

### Makefile and Bash

* Good, because well known and simple
* Bad, because unusual syntax; awkward arguments

### Bash and Python combined

* Good, because each tool where it fits best
* Bad, because two languages and a boundary to justify

## More information

* Decision 3 in the decision plan ([roadmap](../../roadmap.md)).
