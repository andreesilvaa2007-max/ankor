---
status: accepted
date: 2026-11-24
---

# ADR-0066: Documentation language

## Context and problem statement

The repository documentation was written in Portuguese, while software documentation is commonly written in English.

## Decision drivers

* professional, widely readable documentation
* portfolio value
* study notes in the team's language

## Considered options

* Portuguese
* English

## Decision outcome

Chosen option: "English", because English is the professional standard for software documentation and improves the project's reach.

All repository documentation (README, `docs/`, ADRs, file and folder names) is written in English, and commit messages are in English from 2026-11-24. Personal study notes remain in Portuguese outside the repository. The language of CLI messages and source code is decided separately.

### Consequences

* Bad, because earlier commit messages remain in Portuguese

### Confirmation

No Portuguese text remains in the repository documentation.

## Pros and cons of the options

### Portuguese

* Good, because team's native language
* Bad, because less accessible outside Portugal

### English (chosen)

* Good, because professional standard; accessible; better portfolio
* Bad, because translation effort

## More information

* Decision 59a in the decision plan ([roadmap](../../roadmap.md)).
