---
status: accepted
date: 2026-11-23
---

# ADR-0023: How agents discover and use the harness

## Context and problem statement

An agent must know that the harness exists, which commands to use and how to read their results.

## Decision drivers

* serve several agents
* unambiguous results

## Considered options

* `AGENTS.md` and `CLAUDE.md`
* Plus commands and skills in `.claude/`
* MCP server
* Plus `--json` output
* Instructions, skills and `--json` (MCP as an extra)

## Decision outcome

Chosen option: "Instructions, skills and `--json` (MCP as an extra)", because it combines universality, convenience and robustness.

Generated projects include `AGENTS.md` (for any agent), `CLAUDE.md` importing it with `@AGENTS.md`, commands and skills in `.claude/` (`/check`, `/task`), and every command supports `--json`. An MCP server is an optional extra. Because a `CLAUDE.md` created mid-session is not guaranteed to be loaded, `harness new` tells the agent which `AGENTS.md` to read.

### Consequences

* Good, because structured output for agents and CI
* Bad, because instruction files may be ignored by an agent

### Confirmation

Tests check the `--json` output; a manual test with Claude Code.

## Pros and cons of the options

### `AGENTS.md` and `CLAUDE.md`

* Good, because standard; any agent
* Bad, because relies on the agent following text

### Plus commands and skills in `.claude/`

* Good, because shortcuts for Claude Code
* Bad, because agent-specific

### MCP server

* Good, because native, structured integration
* Bad, because significant extra work

### Plus `--json` output

* Good, because robust with little work
* Bad, because relies on the instruction

### Instructions, skills and `--json` (MCP as an extra) (chosen)

* Good, because serves every agent, with shortcuts and structured output
* Bad, because three pieces to maintain

## More information

* Decision 20 in the decision plan ([roadmap](../../roadmap.md)).
