---
status: proposed
date: 2026-11-23
---

# ADR-0017: Isolated environment

## Context and problem statement

The assignment requires a reproducible and isolated environment (sandbox, container or virtual machine). The environment serves the developer, including the editor, and the agent.

## Decision drivers

* reproducibility
* same environment in terminal, editor, CI and agent
* effort appropriate to an academic project

## Considered options

* Docker
* Podman
* Virtual machine with Vagrant
* Nix
* Docker and devcontainer
* Devcontainer for people, hardened sandbox for the agent

## Decision outcome

Chosen option: "Docker and devcontainer", because it gives everyone one environment; for an academic project, convenience outweighs weaker isolation.

Each project has a `Dockerfile`, a `compose.yaml` and a `.devcontainer/devcontainer.json`. The same container is used by people and by the agent.

### Consequences

* Good, because no "works on my machine", including the editor
* Bad, because the agent is not strongly isolated (accepted limitation)

### Confirmation

The end-to-end test runs `harness check` inside the container.

## Pros and cons of the options

### Docker

* Good, because industry standard, covered in class, supported by CI
* Bad, because root daemon; the editor runs outside the container

### Podman

* Good, because rootless and daemonless
* Bad, because subtle differences in permissions and networking

### Virtual machine with Vagrant

* Good, because strongest isolation (own kernel)
* Bad, because slow, heavy, hard to use in CI

### Nix

* Good, because rigorous reproducibility
* Bad, because steep learning curve; no isolation

### Docker and devcontainer (chosen)

* Good, because same environment in the editor and in Codespaces
* Bad, because the devcontainer shares the project folder and Git credentials with the host

### Devcontainer for people, hardened sandbox for the agent

* Good, because strong isolation for the agent
* Bad, because more work

## More information

* Decision 15 in the decision plan ([roadmap](../../roadmap.md)).
* The agent's permissions mitigate the weaker isolation, see [ADR-0057](0057-agent-permissions.md) and [ADR-0065](0065-agent-access-to-environment-configuration.md).
