---
status: proposed
date: 2026-11-24
---

# ADR-0065: Agent access to environment configuration

## Context and problem statement

If the task agent could edit `compose.yaml`, the `Dockerfile` or `.devcontainer/`, it could add a mount of the host's `~/.claude`; the next task's container would then expose the user's memory and configuration, bypassing [ADR-0057](0057-agent-permissions.md).

## Decision drivers

* keep the isolation guarantees of the agent
* keep environment changes visible to people

## Considered options

* Forbidden
* Allowed, with a separate container configuration for the agent
* Allowed, with validation of mounts and privileges
* Forbidden, and the agent explains needed changes in the pull request

## Decision outcome

Chosen option: "Forbidden, and the agent explains needed changes in the pull request", because whoever controls the container configuration controls what the container can see; the environment is also a rule.

`Dockerfile`, `compose.yaml` and `.devcontainer/` are added to the files the task agent may not edit. `AGENTS.md` instructs the agent to describe any required environment change in the pull request summary so that a person can make it.

### Consequences

* Good, because the agent cannot widen its own sandbox
* Bad, because environment changes need a person

### Confirmation

Tests check that the generated settings deny edits to these files.

## Pros and cons of the options

### Forbidden

* Good, because closes the gap simply
* Bad, because new container tools require a person

### Allowed, with a separate container configuration for the agent

* Good, because the agent can change files for people
* Bad, because the agent no longer runs in the same environment as people

### Allowed, with validation of mounts and privileges

* Good, because flexible
* Bad, because easy to miss a case (privileged mode, Docker socket)

### Forbidden, and the agent explains needed changes in the pull request (chosen)

* Good, because secure; the request is recorded and visible in review

## More information

* Decision 49b in the decision plan ([roadmap](../../roadmap.md)).
