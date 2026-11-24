---
status: accepted
date: 2026-11-24
---

# ADR-0056: Agent credentials in the container

## Context and problem statement

The container does not have the host's login; options are a subscription login, a long-lived subscription token or an API key.

## Decision drivers

* use the existing plan without extra cost
* do not expose the host's personal configuration
* keep credentials out of Git

## Considered options

* Mount the host's `~/.claude`
* API key
* Subscription token
* Login inside the container, stored in a dedicated volume
* Volume login by default, token as alternative, API key documented

## Decision outcome

Chosen option: "Volume login by default, token as alternative, API key documented", because it uses the existing plan without exposing the host's personal configuration.

By default, `harness agent login` (also offered by `doctor --fix`) logs in once inside the container and stores the credentials in a dedicated Docker volume. Alternatively, a long-lived subscription token is passed through `compose.yaml` from the host environment or a Git-ignored `.env`. API keys are documented. The host's `~/.claude` is never mounted. CI needs no credentials.

### Consequences

* Bad, because manual step on first use

### Confirmation

`harness doctor` shows the active authentication method.

## Pros and cons of the options

### Mount the host's `~/.claude`

* Good, because simple
* Bad, because exposes history, memory and other projects

### API key

* Good, because standard for automation
* Bad, because billed separately

### Subscription token

* Good, because uses the plan; only the token enters
* Bad, because the token must be protected

### Login inside the container, stored in a dedicated volume

* Good, because nothing personal enters
* Bad, because manual first step

### Volume login by default, token as alternative, API key documented (chosen)

* Good, because flexible and secure by default
* Bad, because three paths to document

## More information

* Decision 48 in the decision plan ([roadmap](../../roadmap.md)).
