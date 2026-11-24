---
status: proposed
date: 2026-11-23
---

# ADR-0009: Pack configuration format

## Context and problem statement

Each pack is described by a configuration file read by the harness.

## Decision drivers

* team familiarity
* safe parsing
* clear errors

## Considered options

* YAML
* TOML
* JSON
* Python file
* TOML with validation

## Decision outcome

Chosen option: "YAML", because it is the format the team knows and the one used by the other tools in the project.

Packs are described in `pack.yaml`, always loaded with `yaml.safe_load` and validated on load.

### Consequences

* Good, because validation catches YAML pitfalls
* Bad, because one more dependency

### Confirmation

The ruff security rules flag any use of unsafe YAML loading.

## Pros and cons of the options

### YAML (chosen)

* Good, because familiar to the team and used by GitHub Actions, Compose and pre-commit
* Bad, because PyYAML dependency
* Bad, because pitfalls such as `no` becoming `false`

### TOML

* Good, because built into Python (`tomllib`), consistent with `pyproject.toml`
* Bad, because less elegant for nested structures

### JSON

* Good, because built into Python
* Bad, because no comments; tedious to write

### Python file

* Good, because flexible
* Bad, because a pack could run arbitrary code

### TOML with validation

* Good, because no dependencies and clear errors
* Bad, because less familiar to the team

## More information

* Decision 8 in the decision plan ([roadmap](../../roadmap.md)).
