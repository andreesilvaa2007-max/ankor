---
status: accepted
date: 2026-11-24
---

# ADR-0064: General documentation and architecture

## Context and problem statement

The documentation grew without a defined structure. Diátaxis, The Good Docs Project and arc42 are recognised references.

## Decision drivers

* each reader finds what they need
* versioned diagrams

## Considered options

* Diátaxis only
* Diátaxis and Good Docs
* Full arc42
* Diátaxis, Good Docs and reduced arc42
* Plus Mermaid diagrams

## Decision outcome

Chosen option: "Plus Mermaid diagrams", because it uses recognised frameworks and versioned diagrams.

`docs/` is organised as `tutorial/`, `how-to/`, `reference/` and `explanation/`. Pages follow The Good Docs Project templates for their type. The architecture document uses the relevant arc42 sections (goals, context and scope, solution strategy, building blocks, cross-cutting concepts, decisions, risks) with Mermaid diagrams.

### Consequences

* Bad, because links must be updated

### Confirmation

`docs/` contains the four Diátaxis sections.

## Pros and cons of the options

### Diátaxis only

* Good, because clear structure
* Bad, because no page templates

### Diátaxis and Good Docs

* Good, because templates per type
* Bad, because architecture unstructured

### Full arc42

* Good, because complete architecture
* Bad, because twelve sections, excessive

### Diátaxis, Good Docs and reduced arc42

* Good, because balanced
* Bad, because no diagrams

### Plus Mermaid diagrams (chosen)

* Good, because text diagrams reviewed in diffs
* Bad, because folders to reorganise

## More information

* Decision 60d in the decision plan ([roadmap](../../roadmap.md)).
