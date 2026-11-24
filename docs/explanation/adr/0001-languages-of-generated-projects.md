---
status: proposed
date: 2026-11-23
---

# ADR-0001: Languages of generated projects

## Context and problem statement

The harness must generate projects in one or more languages. The assignment leaves the stack open, but the course focused on Java (Maven, JUnit, JaCoCo, NullAway, LiquidJava).

## Decision drivers

* cover the practical topics of the course
* demonstrate that the harness is reusable
* keep the scope manageable

## Considered options

* Java (Maven) only
* Java and Python, both complete
* Java and JavaScript/TypeScript
* Python only
* Java as the main pack, modular structure and a minimal second example

## Decision outcome

Chosen option: "Java as the main pack, modular structure and a minimal second example", because it provides depth on the course topics and proves extensibility without duplicating the work.

Java with Maven is the main, complete pack. Each language is a self-contained pack, and a minimal Python pack (build and tests only) demonstrates that new languages can be added without changing the core. A how-to guide explains how to add a language.

### Consequences

* Good, because the pack architecture is validated by a second example
* Bad, because the Python pack is a documented limitation

### Confirmation

The end-to-end test generates a project for each pack and runs `harness check`.

## Pros and cons of the options

### Java (Maven) only

* Good, because covers every practical topic of the course
* Good, because less work, so higher quality
* Bad, because does not demonstrate other languages

### Java and Python, both complete

* Good, because demonstrates reuse with two real languages
* Bad, because two complete configurations to maintain

### Java and JavaScript/TypeScript

* Good, because widely used ecosystem
* Bad, because fragmented tooling
* Bad, because not covered by the course

### Python only

* Good, because fastest to set up
* Bad, because loses the Java topics (Maven, NullAway, LiquidJava)

### Java as the main pack, modular structure and a minimal second example (chosen)

* Good, because demonstrates reuse at a risk close to Java only
* Good, because includes a guide for adding languages
* Bad, because the second pack is intentionally incomplete

## More information

* Decision 1a in the decision plan ([roadmap](../../roadmap.md)).
