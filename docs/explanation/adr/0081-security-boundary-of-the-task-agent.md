---
status: accepted
date: 2026-11-30
---

# ADR-0081: Security boundary of the task agent

## Context and problem statement

[ADR-0057](0057-agent-permissions.md) restricts the task agent with Claude Code permission rules and lets it commit locally. An automated security review showed that these rules are not a boundary: the agent may run the build tool (`./mvnw`), and the build runs whatever `pom.xml` says, so the agent can write any file under `/workspace`, which is the project folder on the host. Three files written that way would run code on the host: a Compose override or `.env` (read by the next `docker compose` that Ankor runs on the host, for example to mount the whole disk), Git hooks or `.git/config` (run by `git` on the host), and the agent's own settings for its next attempt. Where must the boundary be?

## Decision drivers

* nothing the agent writes may run on the host
* the agent can still build, test and edit the project
* simple enough to explain and to finish before the delivery date

## Considered options

* Permission rules only
* Host-side boundary: read-only `.git`, commits by Ankor, protected files restored after each attempt
* A separate copy of the project for each task
* No network for the agent's container

## Decision outcome

Chosen option: "Host-side boundary: read-only `.git`, commits by Ankor, protected files restored after each attempt", because it closes the three paths with small, testable changes and keeps the flow of [ADR-0080](0080-verification-of-the-task-agent-from-the-host.md).

* The project's `.git` and `.ankor` folders are mounted read-only in the agent's container (`.ankor` holds the agent's settings and Ankor's task records, which Ankor writes on the host; a link placed there could otherwise redirect those writes to any file of the host). The agent no longer commits; Ankor commits its changes on the host, with commit hooks and `core.fsmonitor` disabled for those commands. This supersedes "the agent only commits locally" in ADR-0057.
* Before each attempt Ankor saves the contents of the protected files (container configuration including Compose overrides and `.env`, the Maven Wrapper, Git's `config` and hooks, `.github/`, `.ankor/`, `AGENTS.md`, `CLAUDE.md`, `.claude/`). After the attempt, before it runs anything else, it writes every changed or deleted protected file back from those contents (not with `git checkout`, so no path is read as a pattern and untracked files such as `.env` are covered), deletes protected files that appeared, replaces symbolic links on protected paths, and tells the agent it may not change them. If a file cannot be put back exactly, the task stops without pushing or opening a pull request. Git commands on the host also take paths literally.
* Ankor always runs `docker compose -f compose.yaml`, so override files are never read.
* The permission rules of ADR-0057 stay, extended to the same files, as a first line of defence.

### Consequences

* Good, because a file the agent writes can no longer run on the host.
* Bad, because the agent's commits are replaced by one commit per attempt made by Ankor.
* Bad, because a residual risk remains: the agent's container has network access (needed for the agent's API and for Maven), so the agent could send project files elsewhere. Closing it needs a network policy for the container, left for later.

### Confirmation

Unit tests of `ankor task`: a changed or new protected file (for example `compose.override.yaml`) is restored and reported; the agent's container gets `.git` read-only; commits are made by Ankor with the task trailers.

## Pros and cons of the options

### Permission rules only

* Good, because nothing to add
* Bad, because the build tool can write any file, so the rules are not a boundary

### Host-side boundary (chosen)

* Good, because it closes every path that runs code on the host
* Bad, because the agent does not choose its own commits

### A separate copy of the project for each task

* Good, because the host's project is untouched until the result is accepted
* Bad, because copying, syncing and merging back is more work than the time allows

### No network for the agent's container

* Good, because it also closes exfiltration
* Bad, because the agent needs its API and Maven needs to download dependencies

## More information

* Raised by the automated security review of the agent settings (pull request #30).
