---
status: proposed
date: 2026-11-23
---

# ADR-0008: Code organisation

## Context and problem statement

The harness code contains commands, integrations with external tools and language-specific knowledge.

## Decision drivers

* clear responsibilities
* testability with mocks
* add languages without changing the core

## Considered options

* Single file
* One file per command
* Layers with packs written in Python
* Plugins through entry points
* Layers plus packs described by configuration

## Decision outcome

Chosen option: "Layers plus packs described by configuration", because each layer has one responsibility and packs behave like folder-based plugins.

`cli` → `commands` → `services`, plus `models` for validated configuration. Language packs live in `packs/<language>/` (`pack.yaml` and `template/`) and are discovered automatically.

### Consequences

* Good, because commands are testable without real Docker
* Bad, because pack configuration must be validated strictly

### Confirmation

Unit tests mock the services; the Python pack requires no core changes.

## Pros and cons of the options

### Single file

* Good, because everything in one place
* Bad, because becomes impossible to navigate

### One file per command

* Good, because easy to find each command
* Bad, because shared code scattered

### Layers with packs written in Python

* Good, because testable layers
* Bad, because adding a language requires programming

### Plugins through entry points

* Good, because highly extensible
* Bad, because advanced mechanisms, excessive for the size

### Layers plus packs described by configuration (chosen)

* Good, because `services/` isolates each external tool
* Good, because a new language is a folder with `pack.yaml` and templates
* Bad, because anything that does not fit in configuration is limited

## More information

* Decision 7 in the decision plan ([roadmap](../../roadmap.md)).
