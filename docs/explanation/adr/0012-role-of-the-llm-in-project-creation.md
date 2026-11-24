---
status: accepted
date: 2026-11-23
---

# ADR-0012: Role of the LLM in project creation

## Context and problem statement

Project files could be produced by templates or by an LLM working from documentation.

## Decision drivers

* deterministic, reproducible and testable baseline
* use the LLM where flexibility pays off

## Considered options

* Templates only
* LLM generates everything
* Templates, then optional LLM customisation (`--describe`)
* LLM only helps write the templates
* LLM drafts new packs (`harness pack create`)

## Decision outcome

Chosen options: "Templates, then optional LLM customisation (`--describe`)", "LLM drafts new packs (`harness pack create`)", because the harness baseline must be reliable: the supervisor should not be as unpredictable as what it supervises.

Templates always generate the baseline. `harness new … --describe "…"` optionally runs `harness task` to create initial domain code. `harness pack create <language>` drafts a pack that is validated and reviewed by a person; it is implemented after the core.

### Consequences

* Good, because LLM output is always verified and reviewed
* Bad, because `pack create` is deferred

### Confirmation

Without the LLM, the end-to-end test always generates the same project.

## Pros and cons of the options

### Templates only

* Good, because fully deterministic
* Bad, because does not use the LLM

### LLM generates everything

* Good, because maximum flexibility
* Bad, because non-deterministic, may hallucinate versions, hard to test, slow and costly

### Templates, then optional LLM customisation (`--describe`) (chosen)

* Good, because reliable baseline with optional smart content
* Good, because reuses `harness task`
* Bad, because the LLM step is not reproducible

### LLM only helps write the templates

* Good, because responsible use; deterministic product
* Bad, because the LLM is outside the product

### LLM drafts new packs (`harness pack create`) (chosen)

* Good, because supports the add-a-language guide; result is fixed after review
* Bad, because extra work

## More information

* Decision 11a in the decision plan ([roadmap](../../roadmap.md)).
