---
status: accepted
date: 2026-11-24
---

# ADR-0078: Product name

## Context and problem statement

The provisional name `harness` was generic, taken on PyPI and easily confused with the CI/CD company Harness. The repository name also contained a spelling mistake.

## Decision drivers

* short to type
* publishable under the same name everywhere
* meaningful metaphor
* no confusing collision in the same field

## Considered options

* `harness`
* `tether`
* `seharness`
* Padok (paddock)
* Keel (with a `keel-harness` package)
* Ankor

## Decision outcome

Chosen option: "Ankor", because it is short, unique and publishable under the same name for the command, the package and the repository, with a clear metaphor.

The product is named **Ankor**. The command is `ankor`, the Python package and module are `ankor` (`src/ankor/`), the project configuration is `.ankor.yaml` with runtime data in `.ankor/`, environment variables use the `ANKOR_` prefix, user packs live in `~/.config/ankor/packs/`, and the repository is `ankor`. The word *harness* remains the name of the concept: Ankor is a software engineering harness.

The name is a stylised form of *anchor*. An anchor keeps a ship from drifting with the current; Ankor keeps a project from drifting in quality, versions and conventions, even while an AI agent makes fast changes. In software, an anchor is also a stable reference point: `ankor check` is the fixed reference every change is measured against.

### Consequences

* Good, because the same name can be used on PyPI, GitHub and the command line
* Bad, because the spelling may be mistaken for a typo of anchor

### Confirmation

No command, file or variable named `harness` remains in the repository; the repository is `ankor`.

## Pros and cons of the options

### `harness`

* Good, because descriptive; no change needed
* Bad, because taken on PyPI; generic; confusable with the company Harness

### `tether`

* Good, because short; free on PyPI
* Bad, because common word; shares its name with a well-known cryptocurrency

### `seharness`

* Good, because descriptive; free on PyPI
* Bad, because long to type

### Padok (paddock)

* Good, because strong metaphor: where horses are harnessed and cars inspected before a race; free on PyPI
* Bad, because a French DevOps and cloud consultancy uses the same name

### Keel (with a `keel-harness` package)

* Good, because precise metaphor: foundation, stability and course
* Bad, because `keel` is taken on PyPI; keel.sh is a Kubernetes tool

### Ankor (chosen)

* Good, because short; free on PyPI under the same name everywhere; clear metaphor of not drifting
* Bad, because looks like a misspelling of anchor; sounds like Anchore and Ankra

## More information

* Decision 61 in the decision plan ([roadmap](../../roadmap.md)).
* Padok and Keel were considered and set aside because of name collisions in the same field.
