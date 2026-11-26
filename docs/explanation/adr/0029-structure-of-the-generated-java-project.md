---
status: accepted
date: 2026-11-26
---

# ADR-0029: Structure of the generated Java project

## Context and problem statement

A generated Java project needs some code so that it builds, runs and passes the final `ankor check` from the start; in Java, the folder structure must match the package. Any code Ankor writes, however, has nothing to do with what the project is for, so it must be as small as possible and clearly marked as a starting point to replace.

## Decision drivers

* no domain code that has nothing to do with the project
* tests and coverage proven to work from the first `ankor check`
* an example of the project's test style for people and agents
* correct package from the start

## Considered options

* A class named after the project with a minimal testable method and a test
* Only the class with `main`, without tests
* The class with `main` and an empty test class
* Only the folders, without code

## Decision outcome

Chosen option: "A class named after the project with a minimal testable method and a test", because it is the smallest code that still proves the build, the tests and the coverage threshold work.

The pack generates `src/main/java/<package>/<Name>.java`, where `<Name>` is the project name in PascalCase (`gestor-de-notas` → `GestorDeNotas`), with a `main` that prints a greeting returned by a small `greeting()` method, and `src/test/java/<package>/<Name>Test.java` with one test for each. The jar's main class is set to it. The class's Javadoc, its test and the project README state that this code is only a starting point to be renamed, changed or deleted. `--package` sets the package (prompted for, with a default derived from the GitHub username and the project name). With `--describe`, the agent request includes replacing the starting point with the domain code.

### Consequences

* Good, because the generated project contains no code unrelated to its purpose.
* Good, because the first `ankor check` already runs a real test and the coverage check.
* Bad, because the starting point does not exercise the static analysis tools with realistic code.

### Confirmation

The integration test checks the class name, the package, the main class in `pom.xml` and the "starting point" notice; a generated project builds in its container and passes `./mvnw verify jacoco:check`.

## Pros and cons of the options

### A class named after the project with a minimal testable method and a test (chosen)

* Good, because tests and coverage are proven from the start
* Good, because the test shows the project's test style
* Bad, because two short files to replace

### Only the class with `main`, without tests

* Good, because minimal
* Bad, because JaCoCo skips the coverage check when no test runs, so the threshold is not enforced until the first test exists

### The class with `main` and an empty test class

* Good, because the test folder and file already exist
* Bad, because an empty test proves nothing and JaCoCo still skips the check

### Only the folders, without code

* Good, because nothing to delete
* Bad, because there is nothing to compile, test or run, and `java -jar` has no main class

## More information

* Decision 27 in the decision plan ([roadmap](../../roadmap.md)).
