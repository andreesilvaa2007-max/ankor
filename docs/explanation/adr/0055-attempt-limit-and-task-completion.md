---
status: accepted
date: 2026-11-24
---

# ADR-0055: Attempt limit and task completion

## Context and problem statement

Without a limit, an impossible task consumes resources. Without a remote there is no pull request; without a person, a prompt blocks forever.

## Decision drivers

* never block or lose work
* work with and without GitHub
* save plan usage

## Considered options

* Always a pull request
* Always a terminal prompt
* Always a local branch and summary
* Hybrid, depending on the situation
* Plus `--list` and `--clean`

## Decision outcome

Chosen option: "Hybrid, depending on the situation", because it works with and without a remote and with and without a person, and stops when there is no progress.

`max_attempts` in `.harness.yaml` (default 3) and `--max-attempts N`; the task stops early if the error list from `harness check --json` repeats. On completion, with a person present the harness shows `git diff --stat` and remaining errors and asks whether to keep, discard, inspect or open a pull request (with GitHub). Without a person, it opens a pull request (draft if `check` failed) when GitHub is configured, or keeps a local branch with a summary in `.harness/tasks/<id>.md`. `--list` and `--clean` are optional extensions.

### Consequences

* Neutral, because the decision has no significant side effects.

### Confirmation

Tests with a simulated agent in interactive and non-interactive modes.

## Pros and cons of the options

### Always a pull request

* Good, because recorded
* Bad, because does not work without GitHub

### Always a terminal prompt

* Good, because immediate
* Bad, because blocks when nobody is present

### Always a local branch and summary

* Good, because never blocks
* Bad, because branches accumulate

### Hybrid, depending on the situation (chosen)

* Good, because works in every case
* Bad, because more code paths

### Plus `--list` and `--clean`

* Good, because avoids accumulation
* Bad, because extra subcommand

## More information

* Decision 47 in the decision plan ([roadmap](../../roadmap.md)).
