---
status: proposed
date: 2026-11-23
---

# ADR-0005: Command-line library

## Context and problem statement

The harness has several subcommands with arguments and options and needs automatically generated help.

## Decision drivers

* explicit code that is easy to explain
* few dependencies
* maturity

## Considered options

* argparse
* Click
* Typer
* Fire
* Manual `sys.argv` parsing

## Decision outcome

Chosen option: "Click", because it is explicit, which makes the code easy to explain, and mature with a single dependency.

Command-line parsing uses Click.

### Consequences

* Good, because consistent help and error messages
* Bad, because slightly more code than Typer

### Confirmation

Commands are tested with Click's `CliRunner`.

## Pros and cons of the options

### argparse

* Good, because standard library, no dependencies
* Bad, because verbose

### Click (chosen)

* Good, because explicit: every argument and option is declared
* Good, because mature and stable, a single dependency
* Bad, because requires understanding decorators

### Typer

* Good, because shorter code, coloured help
* Bad, because built on Click, with more layers and implicit rules

### Fire

* Good, because almost no code
* Bad, because little control, weak help

### Manual `sys.argv` parsing

* Good, because no hidden behaviour
* Bad, because reinvents help, errors and options

## More information

* Decision 4 in the decision plan ([roadmap](../../roadmap.md)).
