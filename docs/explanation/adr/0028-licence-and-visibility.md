---
status: accepted
date: 2026-11-24
---

# ADR-0028: Licence and visibility

## Context and problem statement

Without a licence, a public repository is all rights reserved. Visibility and licence are separate decisions, and other groups work on the same assignment.

## Decision drivers

* avoid copying during the semester
* visible attribution
* authors' names not used for endorsement
* portfolio afterwards

## Considered options

* Public and open source now
* Private until assessment, public afterwards, licence chosen now
* MIT licence
* BSD 3-Clause licence
* Apache 2.0 licence with a NOTICE file
* Generated projects: `--license`, none by default

## Decision outcome

Chosen options: "Private until assessment, public afterwards, licence chosen now", "Apache 2.0 licence with a NOTICE file", "Generated projects: `--license`, none by default", because it meets both attribution requirements and keeps the project open source while protecting it until grading.

The repository stays private until assessment. The harness is licensed under Apache License 2.0 with a [`NOTICE`](https://github.com/andreesilvaa2007-max/ankor/blob/main/NOTICE) file; `pyproject.toml` declares `license = "Apache-2.0"`. `ankor new --license mit|apache-2.0|gpl-3.0|none` sets the generated project's licence (`none` by default) in `LICENSE`, `pom.xml`, `.ankor.yaml` and the README.

### Consequences

* Good, because users may freely modify generated files
* Bad, because only the repository owner can change visibility

### Confirmation

`LICENSE` and `NOTICE` exist at the repository root.

## Pros and cons of the options

### Public and open source now

* Good, because immediate portfolio
* Bad, because plagiarism risk

### Private until assessment, public afterwards, licence chosen now (chosen)

* Good, because protects the work and prepares the portfolio
* Bad, because branch protection and CI minutes are limited for private repositories

### MIT licence

* Good, because short and well known
* Bad, because attribution only in the code

### BSD 3-Clause licence

* Good, because protects the authors' names
* Bad, because attribution only in the code

### Apache 2.0 licence with a NOTICE file (chosen)

* Good, because attribution required in derivatives; forbids use of names; standard in the Java ecosystem
* Bad, because longer to explain

### Generated projects: `--license`, none by default (chosen)

* Good, because no licence imposed without asking
* Bad, because more templates

## More information

* Decision 26 in the decision plan ([roadmap](../../roadmap.md)).
