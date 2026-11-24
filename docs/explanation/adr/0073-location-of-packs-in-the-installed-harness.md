---
status: proposed
date: 2026-11-24
---

# ADR-0073: Location of packs in the installed harness

## Context and problem statement

By default, the wheel contains only the code under `src/harness/`. A `packs/` folder at the repository root would be left out, so the installed harness could not create projects.

## Decision drivers

* packs always shipped with the matching harness version
* follow Python packaging conventions
* avoid works-in-repo-fails-when-installed errors

## Considered options

* Package data in `src/harness/packs/`
* `packs/` at the root, force-included by the build
* Download packs at first use
* Package data with an explicit search order
* Separate `harness-packs` package

## Decision outcome

Chosen option: "Package data with an explicit search order", because it is the convention in established Python projects and ships packs with the exact harness version.

Packs and agent adapters are package data in `src/harness/packs/` and `src/harness/agents/`, read with `importlib.resources`. Packs are searched first in the installed package, then in `~/.config/harness/packs/` ([ADR-0070](0070-user-pack-directory.md)). Packs contain no Python code, only YAML and templates.

### Consequences

* Good, because the installed harness always has matching packs
* Bad, because packs move out of the repository root

### Confirmation

A test builds the wheel, installs it in a temporary environment and runs `harness new`.

## Pros and cons of the options

### Package data in `src/harness/packs/`

* Good, because standard; no special build configuration
* Bad, because packs are no longer at the repository root

### `packs/` at the root, force-included by the build

* Good, because packs stay visible at the root
* Bad, because build-specific configuration; repository and installed paths differ

### Download packs at first use

* Good, because packs could update independently
* Bad, because requires network; fails with a private repository; breaks version matching

### Package data with an explicit search order (chosen)

* Good, because standard, consistent with the user pack directory, easy to test

### Separate `harness-packs` package

* Good, because independent versioning
* Bad, because another package to publish and keep consistent

## More information

* Decision 58 in the decision plan ([roadmap](../../roadmap.md)).
* Precedents: Django keeps the `startproject` template in `django/conf/project_template/`; pre-commit keeps its resources in `pre_commit/resources/`.
* Refines the location given in [ADR-0008](0008-code-organisation.md).
