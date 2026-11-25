# `.env`

> **Status:** implemented (user ids); the agent token part is specified for `ankor agent login`.

## What it is

Per-machine file that Docker Compose reads by itself. `ankor new` creates it with the user and group ids of whoever runs Ankor (`ANKOR_UID`, `ANKOR_GID`), so the container's `dev` user owns the files it writes, also when `docker compose` is run by hand. The user may add a secret such as the agent token. Other lines are kept when Ankor rewrites the ids.

## Purpose

Passes per-user settings and credentials to the container without writing them to the repository. On Windows the ids are not written (there are no numeric user ids; Docker Desktop handles file ownership).

## Example

```sh
# Per-machine settings for Docker Compose; ignored by Git (see .gitignore).
ANKOR_UID=1000
ANKOR_GID=1000
CLAUDE_CODE_OAUTH_TOKEN=…   # optional, added by the user
```

## Ownership

- **Edited after generation by:** Ankor (the ids) and the user (secrets).
- **May the `ankor task` agent change it?** No (reading is denied).

## Notes

Always listed in `.gitignore`; gitleaks blocks commits containing secrets. The exact variable name follows the agent's documentation.

## See also

- [ADR-0056](../../explanation/adr/0056-agent-credentials-in-the-container.md)
- [Overview of generated files](../generated-project.md)
