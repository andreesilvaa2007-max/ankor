---
status: proposed
date: 2026-11-24
---

# ADR-0061: Documentation of generated files

## Context and problem statement

The harness documentation must describe every generated file. Diátaxis classifies this as reference; for project-defined formats, a JSON Schema as the single source with generated reference is common practice.

## Decision drivers

* never out of date
* useful to whoever opens the file
* impossible to forget

## Considered options

* Hand-written page per file
* Plus a header comment
* Plus JSON Schema for our own formats
* Plus Diátaxis
* Plus a CI check

## Decision outcome

Chosen option: "Plus a CI check", because it combines complete reference, a single source for our formats and automatic verification.

Each generated file has a page in `docs/reference/files/` (what it is, purpose, example, who edits it, whether the agent may change it, official documentation). Generated files start with a header comment where the format allows. `.harness.yaml`, `pack.yaml` and `agents/*.yaml` have a JSON Schema exported from Pydantic, generated reference and a `yaml-language-server` modeline. A CI test fails if a template file has no reference page or if the schema or generated reference is stale.

### Consequences

* Good, because editor validation and completion

### Confirmation

The CI test compares template files with reference pages.

## Pros and cons of the options

### Hand-written page per file

* Good, because simple and complete
* Bad, because goes stale

### Plus a header comment

* Good, because context in the file itself
* Bad, because strict JSON has no comments

### Plus JSON Schema for our own formats

* Good, because never stale; editor completion
* Bad, because generation step

### Plus Diátaxis

* Good, because recognised framework
* Bad, because reorganise `docs/`

### Plus a CI check (chosen)

* Good, because no file can be added undocumented
* Bad, because one more test

## More information

* Decision 60a in the decision plan ([roadmap](../../roadmap.md)).
