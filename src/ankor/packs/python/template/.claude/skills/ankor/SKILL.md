---
name: ankor
description: How to verify, run and change this project with Ankor. Use it before changing code, when a check fails, or when unsure which command to run.
---

# Working on this project with Ankor

This project was created by Ankor. Its rules are in `AGENTS.md`; this skill is a short guide to the commands.

## Verify

- `ankor check --fast` while working: only the quick steps.
- `ankor check --json` before finishing. The JSON has one entry per step with `name`, `status` (`ok`, `failed`, `skipped`) and `details`; a step whose dependency failed is `skipped`, so fix the first failure first.
- The task is done only when `ankor check` passes.

## Run

- `ankor run -- <arguments>` builds the program and runs it in the project's container.
- `ankor shell` opens a shell in the same container, for commands such as `uv run pytest`.

## When something fails

1. Read the failing step's output to the end: the real error is usually near the bottom.
2. Fix the cause in the code or the tests; never weaken a test or a threshold.
3. If the fix needs a change to `Dockerfile`, `compose.yaml` or `.devcontainer/`, stop and describe the change instead of making it.
