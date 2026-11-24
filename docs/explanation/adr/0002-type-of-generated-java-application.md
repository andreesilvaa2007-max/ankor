---
status: accepted
date: 2026-11-23
---

# ADR-0002: Type of generated Java application

## Context and problem statement

The generated project needs sample code so that there is something to build, test and analyse. The assessment focuses on the harness, not on the application.

## Decision drivers

* small example that is easy to explain
* support continuous delivery
* team familiarity

## Considered options

* Simple command-line program
* REST API with Spring Boot
* Lightweight API with Javalin
* Library
* Several templates to choose from

## Decision outcome

Chosen option: "Simple command-line program", because it is the simplest example to explain, and the assessment is about the harness.

The Java pack generates a small command-line program. A web template based on Javalin is an optional extension.

### Consequences

* Good, because simple templates
* Bad, because continuous deployment does not apply; only continuous delivery of an artifact

### Confirmation

The generated project builds, its tests pass and its artifact is published in a release.

## Pros and cons of the options

### Simple command-line program (chosen)

* Good, because same kind of program as the lab assignments
* Good, because little code
* Bad, because no real deployment: CD is limited to delivering an artifact

### REST API with Spring Boot

* Good, because enables real deployment
* Good, because most widely used framework
* Bad, because heavy, with much implicit configuration to explain
* Bad, because slow builds

### Lightweight API with Javalin

* Good, because real deployment with little code
* Bad, because less known than Spring

### Library

* Good, because ideal for tests and static analysis
* Bad, because nothing to run in a demonstration

### Several templates to choose from

* Good, because flexible
* Bad, because multiplies maintenance and testing

## More information

* Decision 1b in the decision plan ([roadmap](../../roadmap.md)).
