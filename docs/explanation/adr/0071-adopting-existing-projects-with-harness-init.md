---
status: accepted
date: 2026-11-24
---

# ADR-0071: Adopting existing projects with harness init

## Context and problem statement

The harness only works with projects it created. Adopting an existing project (for example, an existing Maven project) is the most common case for real users.

## Decision drivers

* keep the core scope focused
* cover the adoption use case
* never damage existing files

## Considered options

* Not supported; `harness new` only
* Simple `init`: detect the pack and add only missing files
* Plus a diff and prompt for each existing file
* Plus a baseline `check` for adopted projects
* Documented future work, with the simple `init` as a priority extra

## Decision outcome

Chosen option: "Documented future work, with the simple `init` as a priority extra", because it keeps the core focused while providing a ready design; the simple version is the first extra to implement after the core.

Adoption is documented as future work with a defined design, and the simple `harness init` is the highest-priority extra once the core is complete. Design: detect the pack from existing files (`pom.xml` → Java, `pyproject.toml` → Python); generate `.harness.yaml`, `AGENTS.md`, `CLAUDE.md`, `Dockerfile`, `compose.yaml`, devcontainer, hooks and CI only when absent; never modify existing files; report what is missing for `harness check` to pass (for example, the JaCoCo plugin in `pom.xml`).

### Consequences

* Good, because no risk to existing projects
* Bad, because adopted projects may fail `check` until the reported gaps are fixed

### Confirmation

If implemented: a test adopts a sample Maven project and verifies that no existing file changed.

## Pros and cons of the options

### Not supported; `harness new` only

* Good, because no work
* Bad, because the most common real-world case is left out

### Simple `init`: detect the pack and add only missing files

* Good, because safe; useful
* Bad, because `check` may fail until missing plugins are added

### Plus a diff and prompt for each existing file

* Good, because full control
* Bad, because merging an existing `pom.xml` automatically is hard and error-prone

### Plus a baseline `check` for adopted projects

* Good, because adopted projects are not permanently red
* Bad, because more logic; baseline must be stored

### Documented future work, with the simple `init` as a priority extra (chosen)

* Good, because no impact on the core; the design is ready
* Bad, because the feature may not ship

## More information

* Decision 56 in the decision plan ([roadmap](../../roadmap.md)).
* Automatic merging of existing build files and a baseline mode for `check` are out of scope.
