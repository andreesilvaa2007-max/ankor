---
status: accepted
date: 2026-11-24
---

# ADR-0029: Structure of the generated Java project

## Context and problem statement

The sample code must be substantial enough for the final `check`; in Java, the folder structure must match the package.

## Decision drivers

* testable design
* correct package from the start
* no leftover sample code

## Considered options

* Only `Main` and one test
* Logic separated from `main`
* Plus `--package`
* Plus `--describe` replacing the sample
* Plus `harness run`

## Decision outcome

Chosen option: "Plus `--describe` replacing the sample", because it shows testable design and the project starts with the right package.

`Main.java` handles input and output, `Calculator.java` holds the logic and `CalculatorTest.java` tests it. `--package` sets the package (prompted for, with a default derived from the project name). With `--describe`, the agent request includes creating the domain code and deleting the sample.

### Consequences

* Neutral, because the decision has no significant side effects.

### Confirmation

The end-to-end test uses `--package`.

## Pros and cons of the options

### Only `Main` and one test

* Good, because minimal
* Bad, because little to test and analyse

### Logic separated from `main`

* Good, because testable design
* Bad, because sample files to delete later

### Plus `--package`

* Good, because correct package from the start
* Bad, because one more option

### Plus `--describe` replacing the sample (chosen)

* Good, because consistent with the LLM's role; no leftover code
* Bad, because extra instruction in the agent request

### Plus `harness run`

* Good, because run without knowing Maven
* Bad, because extra command (decided separately)

## More information

* Decision 27 in the decision plan ([roadmap](../../roadmap.md)).
* Sample class names were changed to English (`Calculator`) by [ADR-0067](0067-language-of-cli-messages-values-and-source-code.md).
