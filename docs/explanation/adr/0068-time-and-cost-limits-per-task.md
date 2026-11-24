---
status: proposed
date: 2026-11-24
---

# ADR-0068: Time and cost limits per task

## Context and problem statement

The attempt limit ([ADR-0055](0055-attempt-limit-and-task-completion.md)) does not prevent a single attempt from running for a long time or consuming a large share of the plan. The plan may be shared with other automations. In headless mode the agent reports estimated cost and duration and supports a turn limit; with a subscription, cost is an estimate rather than a charge.

## Decision drivers

* bound time and plan usage
* safe defaults
* transparency

## Considered options

* Attempt limit only
* Timeout per attempt
* Plus a total task timeout
* Plus a turn limit and a cost budget
* Plus conservative defaults and warnings

## Decision outcome

Chosen option: "Plus conservative defaults and warnings", because it bounds both time and plan usage with safe defaults, using data the harness already records.

Per attempt: maximum duration (default 10 minutes) and maximum turns (default 30). Per task: total duration (default 30 minutes) and a cost budget `max_cost_usd`. Limits are configured in `.harness.yaml` (`agent.limits`) and through `--timeout`, `--task-timeout`, `--max-turns` and `--max-cost`. The active limits are shown before the task starts, a warning is printed at 80% of the budget, and the task stops with a recorded reason (`timeout`, `budget reached`). `harness doctor` shows recent usage. The default budget will be set after measuring a typical task.

### Consequences

* Good, because no unbounded tasks
* Bad, because an attempt can slightly exceed the budget because cost is known only afterwards

### Confirmation

Tests with a simulated agent that exceeds each limit.

## Pros and cons of the options

### Attempt limit only

* Good, because nothing new
* Bad, because one attempt may take an hour or use much of the plan

### Timeout per attempt

* Good, because simple; stops stuck agents
* Bad, because does not control cost

### Plus a total task timeout

* Good, because clear upper bound on time
* Bad, because does not control cost

### Plus a turn limit and a cost budget

* Good, because controls both time and usage with data already recorded
* Bad, because cost is only known after each attempt

### Plus conservative defaults and warnings (chosen)

* Good, because safe for users who never change the configuration; transparent
* Bad, because large tasks need explicit options

## More information

* Decision 53 in the decision plan ([roadmap](../../roadmap.md)).
* Exact agent CLI option names are confirmed against the agent's documentation during implementation.
