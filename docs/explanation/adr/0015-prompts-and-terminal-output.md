---
status: proposed
date: 2026-11-23
---

# ADR-0015: Prompts and terminal output

## Context and problem statement

Interactive mode asks questions, and commands display results such as `check` and `doctor`.

## Decision drivers

* robust in any terminal
* clear output for diagnostics

## Considered options

* `click.prompt`
* questionary
* Rich
* InquirerPy
* `click.prompt` plus Rich for output

## Decision outcome

Chosen option: "`click.prompt` plus Rich for output", because prompts matter least; clear `check` and `doctor` output matters most.

Prompts use `click.prompt`; output uses Rich. Status symbols (✓/✗) are allowed; decorative emoji are not.

### Consequences

* Neutral, because the decision has no significant side effects.

### Confirmation

Command tests check the output.

## Pros and cons of the options

### `click.prompt`

* Good, because no new dependency, robust
* Bad, because basic look

### questionary

* Good, because arrow keys and selections
* Bad, because may fail without a TTY

### Rich

* Good, because rich output for results too
* Bad, because prompts without arrow keys

### InquirerPy

* Good, because feature rich
* Bad, because less maintained, excessive

### `click.prompt` plus Rich for output (chosen)

* Good, because robust prompts and clear results
* Bad, because one more dependency

## More information

* Decision 13 in the decision plan ([roadmap](../../roadmap.md)).
