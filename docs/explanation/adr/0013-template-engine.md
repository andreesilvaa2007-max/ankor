---
status: proposed
date: 2026-11-23
---

# ADR-0013: Template engine

## Context and problem statement

Templates contain variable parts (name, package, tools), and some files use GitHub Actions `${{ }}` syntax.

## Decision drivers

* logic support (conditions, loops)
* avoid syntax clashes

## Considered options

* `str.replace`
* `string.Template`
* Jinja2 for every file
* Copier as a library
* Jinja2 only for `*.j2` files

## Decision outcome

Chosen option: "Jinja2 only for `*.j2` files", because Jinja2 is the standard and the `.j2` extension avoids clashes.

Files ending in `.j2` are rendered with Jinja2 and written without the extension; all other files are copied verbatim.

### Consequences

* Good, because static files are copied unchanged

### Confirmation

The end-to-end test checks the generated project.

## Pros and cons of the options

### `str.replace`

* Good, because no dependencies
* Bad, because no logic

### `string.Template`

* Good, because no dependencies
* Bad, because no logic; clashes with `$`

### Jinja2 for every file

* Good, because standard, with logic
* Bad, because clashes with `${{ }}`

### Copier as a library

* Good, because powerful; updates existing projects
* Bad, because the tool would do the core work for us

### Jinja2 only for `*.j2` files (chosen)

* Good, because power where needed; files with variables are obvious
* Bad, because two rules to remember

## More information

* Decision 11b in the decision plan ([roadmap](../../roadmap.md)).
