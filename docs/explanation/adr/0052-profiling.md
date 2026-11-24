---
status: proposed
date: 2026-11-24
---

# ADR-0052: Profiling

## Context and problem statement

Profiling measures where time and memory are spent; benchmarking measures how long things take. Per-step durations already exist in `check --json`. Profiling is covered in a later lab session.

## Decision drivers

* detect performance regressions
* do not pick a profiler before the lab session

## Considered options

* Nothing beyond what exists
* Per-step duration in the normal output
* Plus comparison with previous runs
* Plus `harness profile` (JFR or cProfile)
* Plus profiling of the harness

## Decision outcome

Chosen option: "Plus comparison with previous runs", because it detects regressions from data that is already recorded; program profiling waits for the lab session.

`harness check` prints each step's duration and the total, and compares each step with the average of the last five runs, flagging significant increases.

### Consequences

* Bad, because program profiling is pending

### Confirmation

`check` output shows durations and regression warnings.

## Pros and cons of the options

### Nothing beyond what exists

* Good, because no work
* Bad, because course topic left out

### Per-step duration in the normal output

* Good, because almost no work
* Bad, because simple measurement

### Plus comparison with previous runs (chosen)

* Good, because detects regressions (continuous benchmarking)
* Bad, because previous timings must be read

### Plus `harness profile` (JFR or cProfile)

* Good, because real profiling of the program
* Bad, because tool may differ from the course

### Plus profiling of the harness

* Good, because explains harness slowness
* Bad, because little user value

## More information

* Decision 44 in the decision plan ([roadmap](../../roadmap.md)).
