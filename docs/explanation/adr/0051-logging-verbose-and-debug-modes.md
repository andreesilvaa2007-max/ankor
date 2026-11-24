---
status: accepted
date: 2026-11-24
---

# ADR-0051: Logging, verbose and debug modes

## Context and problem statement

Diagnosis needs complete information; everyday use needs clear messages.

## Decision drivers

* clear messages by default
* information available after a failure

## Considered options

* Normal output only
* `--verbose`
* Plus a log file per run
* Plus `--debug`
* Plus the `logging` module with levels and `HARNESS_LOG_LEVEL`

## Decision outcome

Chosen option: "Plus the `logging` module with levels and `HARNESS_LOG_LEVEL`", because messages stay clear while complete information is available without reproducing the failure.

Python `logging` with levels and `RichHandler`. `--verbose` shows each external command and its output; `--debug` shows the full traceback instead of the friendly message; `HARNESS_LOG_LEVEL` sets the level without flags. Each run writes a full log to `.harness/logs/<timestamp>-<command>.log` (ignored by Git; the 20 most recent are kept), and error messages point to it.

### Consequences

* Neutral, because the decision has no significant side effects.

### Confirmation

A log file is created on every run.

## Pros and cons of the options

### Normal output only

* Good, because simple
* Bad, because hard to debug

### `--verbose`

* Good, because shows executed commands
* Bad, because information lost without the flag

### Plus a log file per run

* Good, because log always available
* Bad, because log rotation

### Plus `--debug`

* Good, because traceback when needed

### Plus the `logging` module with levels and `HARNESS_LOG_LEVEL` (chosen)

* Good, because standard Python approach; Rich integration
* Bad, because concepts to explain

## More information

* Decision 43 in the decision plan ([roadmap](../../roadmap.md)).
