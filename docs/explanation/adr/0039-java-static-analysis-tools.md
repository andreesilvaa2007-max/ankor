---
status: proposed
date: 2026-11-24
---

# ADR-0039: Java static analysis tools

## Context and problem statement

Static analysis comes in several families (formatting, style, bug patterns, property verification) with different costs.

## Decision drivers

* each project chooses its rigour
* cover the tools studied in the course

## Considered options

* Minimum: Spotless and NullAway
* Plus Checkstyle
* Plus Checker Framework
* Plus LiquidJava
* Plus SpotBugs
* All available, chosen at project creation

## Decision outcome

Chosen option: "All available, chosen at project creation", because each project can choose the appropriate level of rigour.

The Java pack offers Spotless, Error Prone with NullAway, Checkstyle, Checker Framework, LiquidJava and SpotBugs. The selection is stored in `.harness.yaml` (`analysis.tools`) and `pom.xml.j2` includes only the selected plugins.

### Consequences

* Bad, because LiquidJava compatibility with Java 21 must be confirmed

### Confirmation

The weekly workflow tests the three profiles.

## Pros and cons of the options

### Minimum: Spotless and NullAway

* Good, because fast; catches null errors
* Bad, because no style or deep verification

### Plus Checkstyle

* Good, because conventions
* Bad, because conflicts with Spotless

### Plus Checker Framework

* Good, because rigorous verification
* Bad, because slow; many annotations

### Plus LiquidJava

* Good, because research tool from FCUL
* Bad, because less mature

### Plus SpotBugs

* Good, because bytecode-level bug detection
* Bad, because slower

### All available, chosen at project creation (chosen)

* Good, because flexible; covers everything
* Bad, because many combinations; conflicts to resolve

## More information

* Decision 34 in the decision plan ([roadmap](../../roadmap.md)).
