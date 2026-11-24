---
status: accepted
date: 2026-11-24
---

# ADR-0063: README template

## Context and problem statement

Standardised README formats include Standard Readme, makeareadme and The Good Docs Project.

## Decision drivers

* predictable structure
* consistency between harness and projects

## Considered options

* Free form
* Standard Readme
* makeareadme
* The Good Docs Project
* Standard Readme, with a simplified version for generated projects

## Decision outcome

Chosen option: "Standard Readme, with a simplified version for generated projects", because it uses a recognised structure shared by the harness and its projects.

This repository's README follows the Standard Readme specification; the generated projects' `README.md.j2` uses a simplified version of the same structure.

### Consequences

* Neutral, because the decision has no significant side effects.

### Confirmation

The README follows the specification's sections.

## Pros and cons of the options

### Free form

* Good, because no work
* Bad, because unpredictable

### Standard Readme

* Good, because specification with a fixed order

### makeareadme

* Good, because friendly
* Bad, because less formal

### The Good Docs Project

* Good, because aligned with Diátaxis
* Bad, because less known

### Standard Readme, with a simplified version for generated projects (chosen)

* Good, because consistent
* Bad, because README must be rewritten

## More information

* Decision 60c in the decision plan ([roadmap](../../roadmap.md)).
