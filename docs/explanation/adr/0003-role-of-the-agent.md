---
status: accepted
date: 2026-11-23
---

# ADR-0003: Role of the agent

## Context and problem statement

The assignment requires the harness to support a coding agent. Integration can range from passive instructions to orchestrating a complete task.

## Decision drivers

* the agent must be central, not decorative
* deterministic verification of the agent's work
* human review before `main`

## Considered options

* Prepare the ground (instructions and hooks)
* Launch the agent in the sandbox
* Orchestrate a complete task (`harness task`)
* Own mini-agent using a model API
* Agent-agnostic support for several agents

## Decision outcome

Chosen option: "Orchestrate a complete task (`harness task`)", because it demonstrates the complete engineering cycle around the agent and can be built in layers.

`harness task "<description>"` creates a branch, runs the agent in headless mode inside the container, runs `harness check`, feeds failures back to the agent, and finishes with commits for human review. It is built in layers: instructions first, then the agent in the container, then orchestration.

### Consequences

* Good, because the agent's output always goes through `harness check` and human review
* Bad, because the agent step is not reproducible

### Confirmation

A test with a simulated agent covers branch, check and result; one documented manual test with the real agent.

## Pros and cons of the options

### Prepare the ground (instructions and hooks)

* Good, because simple; also serves humans
* Bad, because no isolation; the harness does not control usage

### Launch the agent in the sandbox

* Good, because the agent runs inside the controlled environment
* Bad, because login inside the container must be configured

### Orchestrate a complete task (`harness task`) (chosen)

* Good, because shows the full cycle: agent, verification, review, CI
* Good, because can be built in layers that degrade safely
* Bad, because more work
* Bad, because real tests consume plan usage

### Own mini-agent using a model API

* Good, because insight into how agents work
* Bad, because much work and cost; the assignment asks to support existing agents

### Agent-agnostic support for several agents

* Good, because no vendor lock-in
* Bad, because requires testing several agents and accounts

## More information

* Decision 2 in the decision plan ([roadmap](../../roadmap.md)).
* How a task ends (pull request, terminal prompt or local branch) was revised in [ADR-0055](0055-attempt-limit-and-task-completion.md): without a remote repository there is no pull request.
