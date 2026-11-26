---
status: accepted
date: 2026-11-24
---

# ADR-0033: Java test framework and libraries

## Context and problem statement

Java projects need a test framework and, optionally, assertion and mocking libraries.

## Decision drivers

* familiarity from the course
* readable tests
* no unused dependencies

## Considered options

* JUnit 5 only
* JUnit 5 and AssertJ
* JUnit 5, AssertJ and Mockito
* JUnit 5 with parameterised tests
* JUnit 5 with parameterised tests and AssertJ; Mockito when needed

## Decision outcome

Chosen option: "JUnit 5 with parameterised tests and AssertJ; Mockito when needed", because it gives readable tests covering many cases without unused dependencies.

The template includes JUnit 5 (Jupiter), `junit-jupiter-params` and AssertJ; the starting-point test uses `assertThat` ([ADR-0029](0029-structure-of-the-generated-java-project.md)). Mockito is not included; `AGENTS.md` says to add it when dependencies need to be mocked.

### Consequences

* Neutral, because the decision has no significant side effects.

### Confirmation

The starting-point test uses `assertThat`; `@ParameterizedTest` is available for the project's own tests.

## Pros and cons of the options

### JUnit 5 only

* Good, because already known
* Bad, because basic assertions

### JUnit 5 and AssertJ

* Good, because readable assertions and better failure messages
* Bad, because one more API

### JUnit 5, AssertJ and Mockito

* Good, because most common combination
* Bad, because Mockito unused in the sample

### JUnit 5 with parameterised tests

* Good, because many cases with little code
* Bad, because syntax to explain

### JUnit 5 with parameterised tests and AssertJ; Mockito when needed (chosen)

* Good, because balanced, with no unused dependencies
* Bad, because two extra APIs

## More information

* Decision 30 in the decision plan ([roadmap](../../roadmap.md)).
