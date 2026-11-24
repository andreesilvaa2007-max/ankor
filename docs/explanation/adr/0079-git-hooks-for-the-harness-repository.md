---
status: accepted
date: 2026-11-24
---

# ADR-0079: Git hooks for the harness repository

## Context and problem statement

The repository has Claude Code hooks in `.claude/` ([ADR-0058](0058-claude-code-hooks.md)), but Claude Code only loads them when a session starts inside the repository, and they only cover agents. Commits made from a session started elsewhere, from an editor or by hand are checked only later, by CI ([ADR-0075](0075-dogfooding-the-harness-manages-its-own-repository.md)). The generated projects already use pre-commit for the same purpose ([ADR-0043](0043-pre-commit-hooks.md)).

## Decision drivers

* every commit is checked, whoever or whatever makes it
* the checks use the same tool versions as CI
* committing stays fast
* the configuration lives in the repository

## Considered options

* Git hooks managed with pre-commit, running the project's own tools
* Global Claude Code hooks filtered to this repository
* Manual checks before each commit, with CI as the safety net
* Both pre-commit and global Claude Code hooks

## Decision outcome

Chosen option: "Git hooks managed with pre-commit, running the project's own tools", because Git runs them on every commit regardless of the editor, the agent or the session, and the same mechanism is used in generated projects.

`.pre-commit-config.yaml` defines local hooks that call the tools through `uv run`, so their versions are the ones in `uv.lock`:

* pre-commit: `ruff format`, `ruff check --fix` and `mypy`;
* commit-msg: `scripts/check_commit_message.py`, which accepts Conventional Commits ([ADR-0024](0024-commit-messages.md)) and the messages Git writes itself (merges, reverts, `fixup!`);
* pre-push: the whole `pytest` suite.

`default_install_hook_types` makes `uv run pre-commit install` install all three. The Claude Code hooks stay, because they give agents feedback right after each edit.

### Consequences

* Good, because a commit that breaks formatting, types or the message convention never reaches a pull request.
* Good, because CI, the hooks and every developer use exactly the same tool versions.
* Bad, because each clone must run `uv run pre-commit install` once.
* Bad, because the commit-msg rule is defined both in `scripts/` and in `.claude/hooks/`; a change to the accepted types must be made in both files.

### Confirmation

`uv run pre-commit run --all-files` passes, a commit with the message `wip` is rejected, and `tests/unit/test_commit_message_script.py` covers accepted and rejected messages.

## Pros and cons of the options

### Git hooks managed with pre-commit, running the project's own tools (chosen)

* Good, because it applies to every commit and every person.
* Good, because it is the mechanism used in generated projects.
* Bad, because it adds a development dependency and a one-time install step.

### Global Claude Code hooks filtered to this repository

* Good, because it reuses the existing hook scripts.
* Bad, because it changes the user's global settings and only covers one person's agent sessions.

### Manual checks before each commit, with CI as the safety net

* Good, because nothing changes.
* Bad, because it depends on remembering to run the checks.

### Both pre-commit and global Claude Code hooks

* Good, because it gives the widest coverage.
* Bad, because the checks are duplicated and there is more to maintain.

## More information

* Decision 64 in the decision plan ([roadmap](../../roadmap.md)).
* [pre-commit documentation](https://pre-commit.com/).
