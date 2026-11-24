---
status: accepted
date: 2026-11-24
---

# ADR-0038: Testing the harness itself

## Context and problem statement

The harness calls external tools; mocks alone do not prove that the parts work together.

## Decision drivers

* confidence in the whole
* CI cost
* no agent cost

## Considered options

* Unit tests only
* Unit and integration tests
* Plus end-to-end tests in CI
* Plus snapshot tests
* Plus a coverage threshold for the harness

## Decision outcome

Chosen option: "Plus end-to-end tests in CI", because the end-to-end test catches broken templates before users do.

pytest at three levels: unit tests with mocked services, integration tests with real git in `tmp_path`, and an end-to-end test in CI that runs `harness new demo --lang <pack> --no-input` and `harness check` with real Docker for each pack. `harness task` is tested with a simulated agent.

### Consequences

* Good, because the agent is always simulated in automated tests
* Bad, because no coverage threshold for the harness

### Confirmation

`ci.yml` runs all three levels.

## Pros and cons of the options

### Unit tests only

* Good, because fast
* Bad, because no integration evidence

### Unit and integration tests

* Good, because real git in `tmp_path`
* Bad, because Docker and Maven untested

### Plus end-to-end tests in CI (chosen)

* Good, because proves templates, Docker and Maven together
* Bad, because CI minutes

### Plus snapshot tests

* Good, because clear template diffs
* Bad, because golden files to maintain

### Plus a coverage threshold for the harness

* Good, because consistent with what is enforced on projects
* Bad, because more configuration

## More information

* Decision 33 in the decision plan ([roadmap](../../roadmap.md)).
