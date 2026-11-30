---
status: accepted
date: 2026-11-30
---

# ADR-0083: Documentation site built with Zensical

## Context and problem statement

[ADR-0074](0074-documentation-site.md) chose MkDocs with the Material for MkDocs theme to build a site from the Markdown in `docs/`, with `mkdocs build --strict` in CI and publication to GitHub Pages only while the repository is public. When the site was set up, Material for MkDocs announced its end of life: its build prints that it reaches end of life on 5 May 2027 and that until then it only receives critical fixes and security updates. MkDocs itself has had no release since 1.6.1 (August 2024). The same team now develops Zensical, which reads `mkdocs.yml`. Which tool should build the site?

## Decision drivers

* a maintained tool for a site the project keeps after this course
* a strict build that fails on a link to a missing page or anchor
* no changes to the Markdown files, which GitHub also renders

## Considered options

* MkDocs with Material for MkDocs, as in ADR-0074
* Zensical
* MkDocs with its built-in theme
* Markdown only, with a link checker in CI

## Decision outcome

Chosen option: "Zensical", because it is the maintained successor of Material for MkDocs, it reads the existing `mkdocs.yml` and its `--strict` build fails on missing pages and anchors.

* `mkdocs.yml` (the MkDocs format, which Zensical reads) configures the site; Zensical is a development dependency in its own `docs` group.
* `uv run --group docs zensical serve` previews the site; the CI job `documentation site` runs `zensical build --strict`.
* `docs.yml` publishes the site to GitHub Pages on each push to `main`, only while the repository is public, as ADR-0074 decided.
* Links from `docs/` to files outside it (the root `README.md`, `NOTICE`) point to the files on GitHub, because the site only contains `docs/`.

### Consequences

* Good, because the tool is maintained by the team that wrote the theme
* Good, because broken links inside the documentation fail CI
* Bad, because Zensical is young (0.1.x): its options and output may change between versions

### Confirmation

The CI job `documentation site` builds the site in strict mode on every pull request.

## Pros and cons of the options

### MkDocs with Material for MkDocs, as in ADR-0074

* Good, because stable and widely used
* Bad, because both reach the end of their maintenance

### Zensical (chosen)

* Good, because maintained, and reads the same configuration
* Bad, because version 0.1.x

### MkDocs with its built-in theme

* Good, because one dependency fewer
* Bad, because MkDocs itself is no longer released, and the theme lacks the search and dark mode of Material

### Markdown only, with a link checker in CI

* Good, because nothing to maintain
* Bad, because no navigation or search

## More information

* Supersedes [ADR-0074](0074-documentation-site.md).
* Decision 68 in the decision plan ([roadmap](../../roadmap.md)).
* [Zensical](https://zensical.org/), MIT licence.
