---
status: superseded in part by ADR-0081 (commits and the security boundary)
date: 2026-11-24
---

# ADR-0057: Agent permissions

## Context and problem statement

With a shared devcontainer, permissions are the second line of defence; in headless mode nobody can approve requests.

## Decision drivers

* least privilege
* nothing published without verification
* the agent cannot change its own rules or the user's memory

## Considered options

* Skip permission checks
* Allow list
* Plus an explicit deny list
* Plus rules applied only to the task agent
* Plus push and pull requests only by the harness

## Decision outcome

Chosen option: "Plus push and pull requests only by the harness", because it applies least privilege and guarantees by design that nothing reaches the remote unverified.

The harness generates `.ankor/agent-settings.json` for the task agent only. Allowed: editing project files, `ankor check`, `./mvnw`, `git add`, `git commit`, `git diff`, `git status`. Denied: `git push`, `git reset --hard`, `rm -rf`, `curl`, `wget`, reading `.env` and credential files, and editing `.ankor.yaml`, `.github/`, `CLAUDE.md`, `AGENTS.md`, `.claude/` and `.ankor/prompts/`. The agent only commits locally; pushing and pull requests are done by the harness after `check`. The host's `~/.claude` (the user's memory) is never mounted, and any memory the agent creates in the container is discarded after each task; only credentials persist.

### Consequences

* Good, because the user's memory is unreachable; agent memory is per task; instructions are protected
* Bad, because changes to instructions must be made by people

### Confirmation

Tests check the generated settings file.

## Pros and cons of the options

### Skip permission checks

* Good, because never blocks
* Bad, because the agent can do anything, including push

### Allow list

* Good, because least privilege
* Bad, because list needs tuning

### Plus an explicit deny list

* Good, because two layers
* Bad, because more configuration

### Plus rules applied only to the task agent

* Good, because interactive sessions unaffected
* Bad, because two rule sets

### Plus push and pull requests only by the harness (chosen)

* Good, because guaranteed by design

## More information

* Decision 49 in the decision plan ([roadmap](../../roadmap.md)).
* The environment configuration was added to the denied files in [ADR-0065](0065-agent-access-to-environment-configuration.md).
