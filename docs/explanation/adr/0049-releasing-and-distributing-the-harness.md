---
status: superseded in part by ADR-0084 (PyPI)
date: 2026-11-24
---

# ADR-0049: Releasing and distributing the harness

## Context and problem statement

The harness is distributed as a Python package (wheel and sdist); the repository stays private until assessment.

## Decision drivers

* same process as generated projects
* compatible with a private repository

## Considered options

* Tags only, installed from Git
* Wheel and sdist attached to the release
* PyPI
* Wheel, sdist, version from the tag, checksums and attestation
* The above plus PyPI after going public

## Decision outcome

Chosen option: "Wheel, sdist, version from the tag, checksums and attestation", because there is one release process and it works with a private repository; PyPI will be reconsidered after assessment.

A `vX.Y.Z` tag builds the wheel and sdist with `uv build` and publishes them with `SHA256SUMS`. The package version is derived from the Git tag. Attestation runs only for public repositories. From the submitted archive, the harness is installed with `uv tool install .`.

### Consequences

* Good, because assessors can install from the archive
* Bad, because long installation URL

### Confirmation

The release contains the wheel, the sdist and `SHA256SUMS`.

## Pros and cons of the options

### Tags only, installed from Git

* Good, because nothing to publish
* Bad, because built on every machine; requires access

### Wheel and sdist attached to the release

* Good, because package built and tested by CI
* Bad, because long installation URL

### PyPI

* Good, because short installation command
* Bad, because public and irreversible; name probably taken

### Wheel, sdist, version from the tag, checksums and attestation (chosen)

* Good, because same process as generated projects
* Bad, because dynamic versioning to configure

### The above plus PyPI after going public

* Good, because short installation later
* Bad, because only worthwhile if the project is maintained

## More information

* Decision 41 in the decision plan ([roadmap](../../roadmap.md)).
