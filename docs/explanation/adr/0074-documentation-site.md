---
status: superseded by ADR-0083
date: 2026-11-24
---

# ADR-0074: Documentation site

## Context and problem statement

The documentation is Markdown in the repository, which GitHub renders, including Mermaid diagrams. It could also be built into a documentation site from the same files. The repository is private until assessment.

## Decision drivers

* navigation and search
* automatic link checking
* no publication while private

## Considered options

* Markdown in the repository only
* MkDocs with the Material theme, built locally
* Plus automatic publication on GitHub Pages
* MkDocs locally, Pages publication only when the repository is public
* Plus `mkdocs build --strict` in CI

## Decision outcome

Chosen options: "MkDocs locally, Pages publication only when the repository is public", "Plus `mkdocs build --strict` in CI", because it adds navigation, search and automatic link checking without changing the Markdown files, and publishes only once the repository is public.

A `mkdocs.yml` with the Material theme builds a site from the existing Markdown files, including Mermaid diagrams. `uv run mkdocs serve` previews it locally. CI runs `mkdocs build --strict`, which fails on broken links and pages missing from the navigation. A workflow publishes the site to GitHub Pages only when `${{ !github.event.repository.private }}`.

### Consequences

* Good, because link checking is automated
* Bad, because one more development dependency

### Confirmation

`mkdocs build --strict` passes in CI.

## Pros and cons of the options

### Markdown in the repository only

* Good, because no tooling; works on GitHub, in the archive and in Obsidian
* Bad, because no search or navigation sidebar

### MkDocs with the Material theme, built locally

* Good, because professional navigation and search; Python tooling
* Bad, because one more dependency and configuration file

### Plus automatic publication on GitHub Pages

* Good, because public, always up-to-date URL
* Bad, because requires a paid plan and makes the docs public while the repository is private

### MkDocs locally, Pages publication only when the repository is public (chosen)

* Good, because local site now; public site appears automatically later
* Bad, because one more workflow

### Plus `mkdocs build --strict` in CI (chosen)

* Good, because broken links and pages missing from navigation fail CI
* Bad, because one more CI step

## More information

* Decision 60e in the decision plan ([roadmap](../../roadmap.md)).
