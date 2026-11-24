---
status: accepted
date: 2026-11-24
---

# ADR-0072: Additional commands

## Context and problem statement

Beyond the commands already decided, small commands are common in tools of this kind: printing the version, opening a shell in the environment, running the program and cleaning up local artifacts.

## Decision drivers

* everyday use without Docker Compose knowledge
* minimal effort
* safety of destructive commands

## Considered options

* No additional commands
* `--version` only
* `--version` and `shell`
* `--version`, `shell` and `run`
* Plus `clean`

## Decision outcome

Chosen option: "`--version`, `shell` and `run`", because it covers everyday use with little effort; `clean` is deferred because deleting resources needs extra care.

`harness --version` prints the harness version. `harness shell` opens a shell in the project container. `harness run -- <args>` builds and runs the project's program in the container, using the run command declared in `pack.yaml` (so the Python pack supports it too). As an optional extension, `harness clean` removes stopped containers, cache volumes and old logs; it always asks for confirmation and never removes the agent credentials volume without an explicit, separate confirmation.

### Consequences

* Good, because simple demonstration: `harness run -- 12 15 18`

### Confirmation

Tests for `--version`, and for `shell`/`run` with a mocked Docker service.

## Pros and cons of the options

### No additional commands

* Good, because no work
* Bad, because no `--version`; using the container by hand requires Compose knowledge

### `--version` only

* Good, because expected in any tool; supports version checks
* Bad, because the container remains hard to use by hand

### `--version` and `shell`

* Good, because anyone can enter the right environment
* Bad, because no simple way to run the program

### `--version`, `shell` and `run` (chosen)

* Good, because covers verifying, entering the environment and running the program; `run` is declared per pack
* Bad, because two more commands to test

### Plus `clean`

* Good, because easy clean-up of local artifacts
* Bad, because a destructive command needs great care

## More information

* Decision 57 in the decision plan ([roadmap](../../roadmap.md)).
