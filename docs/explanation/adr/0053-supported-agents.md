---
status: accepted
date: 2026-11-24
---

# ADR-0053: Supported agents

## Context and problem statement

`harness task` launches agents in headless mode; each agent has its own command.

## Decision drivers

* no vendor lock-in
* only claim support for what is tested

## Considered options

* Claude Code only
* Claude Code and Codex
* Claude Code, Codex and OpenCode
* Adapters in `agents/<name>.yaml`; Claude Code tested
* Plus OpenCode tested with a free model

## Decision outcome

Chosen option: "Adapters in `agents/<name>.yaml`; Claude Code tested", because it reuses the pack architecture and is honest about what has been tested.

Each agent is described in `agents/<name>.yaml` (installation, headless command template, installation check, output format, supported authentication, permissions), validated with Pydantic and discovered automatically. Claude Code is implemented and tested; Codex and OpenCode ship as untested examples. `harness task --agent <name>` selects the adapter.

### Consequences

* Bad, because Codex and OpenCode adapters are untested (documented limitation)

### Confirmation

The Claude Code adapter is tested manually.

## Pros and cons of the options

### Claude Code only

* Good, because testable
* Bad, because vendor lock-in

### Claude Code and Codex

* Good, because the two best known
* Bad, because requires an OpenAI account to test

### Claude Code, Codex and OpenCode

* Good, because broad
* Bad, because three integrations to test

### Adapters in `agents/<name>.yaml`; Claude Code tested (chosen)

* Good, because same architecture as packs
* Bad, because very different agents may not fit

### Plus OpenCode tested with a free model

* Good, because two agents proven; saves plan usage
* Bad, because extra setup

## More information

* Decision 45 in the decision plan ([roadmap](../../roadmap.md)).
