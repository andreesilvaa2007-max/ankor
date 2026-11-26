---
status: accepted
date: 2026-11-24
---

# ADR-0067: Language of CLI messages, values and source code

## Context and problem statement

The documentation is in English ([ADR-0066](0066-documentation-language.md)). While translating it, the analysis profile names (`basico`, `recomendado`, `rigoroso`) and the sample code (`Calculadora.java`) were still in Portuguese.

## Decision drivers

* consistency with the documentation
* professional standard
* agents work best with English code and messages

## Considered options

* Everything in English
* Code and values in English, CLI messages in Portuguese
* English with internationalisation and a Portuguese translation
* Code in English, values and messages in Portuguese

## Decision outcome

Chosen option: "Everything in English", because it is consistent with the documentation and with professional practice.

CLI messages, option values (`basic`, `recommended`, `strict`), harness source identifiers and the generated starting-point code (its comments, test names and greeting) are in English; the class name comes from the project name.

### Consequences

* Good, because one language across documentation, terminal and code

### Confirmation

No Portuguese identifiers or messages in the harness source or templates.

## Pros and cons of the options

### Everything in English (chosen)

* Good, because consistent with the documentation; professional standard
* Bad, because Portuguese users read English messages

### Code and values in English, CLI messages in Portuguese

* Good, because Portuguese users read errors in their language
* Bad, because terminal and documentation in different languages

### English with internationalisation and a Portuguese translation

* Good, because most complete
* Bad, because extra work with no assessment value

### Code in English, values and messages in Portuguese

* Bad, because contradicts the documentation

## More information

* Decision 59b in the decision plan ([roadmap](../../roadmap.md)).
