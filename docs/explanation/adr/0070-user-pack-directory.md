---
status: proposed
date: 2026-11-24
---

# ADR-0070: User pack directory

## Context and problem statement

Packs currently live only inside the harness, so adding a language requires changing the harness or forking it.

## Decision drivers

* extend without changing the core
* minimal implementation effort
* no surprises when names collide

## Considered options

* Bundled packs only
* Plus a user directory
* Plus `HARNESS_PACKS_PATH` with several directories
* Plus `pack list` and `pack validate`
* Plus installing packs from Git repositories

## Decision outcome

Chosen options: "Plus a user directory", "Plus `pack list` and `pack validate`", because it demonstrates extensibility with minimal effort; a search path variable has no use case in this project and can be added later without changes elsewhere.

The harness discovers bundled packs and packs in `~/.config/harness/packs/`. A user pack with the same name as a bundled pack does not override it; a warning is shown. As an optional extension, `harness pack list` shows available packs and their origin, and `harness pack validate <dir>` checks a pack (format, template files, and a trial `new` plus `check`). There is no `HARNESS_PACKS_PATH` variable.

### Consequences

* Good, because new languages without changing the harness
* Bad, because user packs are not covered by our CI

### Confirmation

A test discovers a pack placed in a temporary user directory.

## Pros and cons of the options

### Bundled packs only

* Good, because only tested packs are available
* Bad, because adding a language means changing the harness

### Plus a user directory (chosen)

* Good, because clear demonstration of extensibility with very little code
* Bad, because user packs are not tested by our CI

### Plus `HARNESS_PACKS_PATH` with several directories

* Good, because supports team-shared pack repositories, packs under development and CI checkouts
* Bad, because another mechanism to explain and test, with no current use case

### Plus `pack list` and `pack validate` (chosen)

* Good, because pack authors can verify their packs; complements `pack create`
* Bad, because two more subcommands

### Plus installing packs from Git repositories

* Good, because pack ecosystem
* Bad, because running unreviewed third-party templates is a security risk; excessive for the project's scope

## More information

* Decision 55 in the decision plan ([roadmap](../../roadmap.md)).
* `pack list` and `pack validate` are optional extras.
