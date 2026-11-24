---
status: accepted
date: 2026-11-23
---

# ADR-0010: Pack validation

## Context and problem statement

`pack.yaml` files must be validated when loaded, with clear error messages.

## Decision drivers

* little custom code
* detailed errors

## Considered options

* Hand-written `if` statements
* dataclasses and a custom validator
* Pydantic
* JSON Schema
* Pydantic with exported JSON Schema

## Decision outcome

Chosen option: "Pydantic", because it gives detailed errors with little code and can export a JSON Schema later.

Configuration models (`Pack`, `ProjectConfig`, agent adapters) are Pydantic models.

### Consequences

* Good, because the model documents the format
* Bad, because large dependency

### Confirmation

Tests load invalid `pack.yaml` files and check the error messages.

## Pros and cons of the options

### Hand-written `if` statements

* Good, because no dependencies
* Bad, because repetitive and incomplete

### dataclasses and a custom validator

* Good, because no dependencies; documented structure
* Bad, because validator to write

### Pydantic (chosen)

* Good, because most used validation library; automatic detailed errors
* Good, because exports JSON Schema
* Bad, because large dependency; validation derived implicitly from type hints

### JSON Schema

* Good, because language-independent standard; editor completion
* Bad, because verbose schema written by hand

### Pydantic with exported JSON Schema

* Good, because validation and completion
* Bad, because extra maintenance step

## More information

* Decision 9 in the decision plan ([roadmap](../../roadmap.md)).
* JSON Schema export is now used for documentation, see [ADR-0061](0061-documentation-of-generated-files.md).
