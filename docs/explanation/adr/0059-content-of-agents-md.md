---
status: proposed
date: 2026-11-24
---

# ADR-0059: Content of AGENTS.md

## Context and problem statement

`AGENTS.md` is what the agent knows about the project; too little causes mistakes, too much wastes context.

## Decision drivers

* accurate instructions per project
* never out of date
* team notes preserved

## Considered options

* Commands and definition of done
* Plus structure and conventions
* Plus how to work and what to do when stuck
* Generated from `.harness.yaml`
* Plus a `doctor` warning and `harness regenerate`

## Decision outcome

Chosen options: "Generated from `.harness.yaml`", "Plus a `doctor` warning and `harness regenerate`", because instructions match the project and follow configuration changes.

`AGENTS.md` is rendered from `AGENTS.md.j2` with commands and definition of done, structure, conventions, way of working, what not to do and why, and the dependency policy; only active tools and thresholds are mentioned. As an optional extension, the generated part sits between `<!-- harness:begin -->` and `<!-- harness:end -->` with a free "Project notes" section outside; `harness doctor` warns when the block is stale and `harness regenerate [file]` shows a diff, asks for confirmation and rewrites only the block. People run it; the agent cannot edit `AGENTS.md`.

### Consequences

* Bad, because `regenerate` is an optional extension

### Confirmation

Template tests with each analysis profile.

## Pros and cons of the options

### Commands and definition of done

* Good, because short
* Bad, because the agent ignores conventions

### Plus structure and conventions

* Good, because rules followed first time
* Bad, because longer

### Plus how to work and what to do when stuck

* Good, because fewer wasted attempts
* Bad, because must be well written

### Generated from `.harness.yaml` (chosen)

* Good, because accurate for each project
* Bad, because stale if `.harness.yaml` changes

### Plus a `doctor` warning and `harness regenerate` (chosen)

* Good, because instructions never mislead the agent
* Bad, because new command

## More information

* Decision 51 in the decision plan ([roadmap](../../roadmap.md)).
