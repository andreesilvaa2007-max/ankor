---
status: proposed
date: 2026-11-24
---

# ADR-0048: Releases of generated projects

## Context and problem statement

The version appears both in the tag and in `pom.xml`; users cannot verify an artifact's integrity or origin.

## Decision drivers

* a single source for the version
* integrity
* provenance

## Considered options

* Changelog and ZIP
* Plus `SHA256SUMS`
* Plus the version taken from the tag (`${revision}`)
* Plus a Docker image
* Plus build provenance attestation when public

## Decision outcome

Chosen options: "Plus the version taken from the tag (`${revision}`)", "Plus build provenance attestation when public", because the tag is the only source of the version, and attestation switches on automatically when the repository becomes public.

A `vX.Y.Z` tag publishes the changelog, the ZIP and `SHA256SUMS`. The workflow runs `./mvnw -Drevision=X.Y.Z package`; `pom.xml` uses `${revision}` (Maven CI-friendly versions) with `0.0.0-SNAPSHOT` as the development default. `actions/attest-build-provenance` runs only when `${{ !github.event.repository.private }}`.

### Consequences

* Bad, because no attestation while the repository is private

### Confirmation

`sha256sum -c` and `gh attestation verify` succeed.

## Pros and cons of the options

### Changelog and ZIP

* Good, because already decided
* Bad, because versions may diverge

### Plus `SHA256SUMS`

* Good, because integrity
* Bad, because versions may diverge

### Plus the version taken from the tag (`${revision}`) (chosen)

* Good, because cannot get out of sync
* Bad, because `${revision}` to explain

### Plus a Docker image

* Good, because no Java needed
* Bad, because large

### Plus build provenance attestation when public (chosen)

* Good, because proves the artifact was built by CI
* Bad, because requires a paid plan for private repositories

## More information

* Decision 40 in the decision plan ([roadmap](../../roadmap.md)).
