# `.env`

> **Status:** specification. The example is illustrative.

## What it is

Optional file created by the user with secret variables, such as the agent token.

## Purpose

Passes credentials to the container without writing them to the repository.

## Example

```sh
AGENT_TOKEN=…
```

## Ownership

- **Edited after generation by:** The user.
- **May the `harness task` agent change it?** No (reading is denied).

## Notes

Always listed in `.gitignore`; gitleaks blocks commits containing secrets. The exact variable name follows the agent's documentation.

## See also

- [ADR-0056](../../explanation/adr/0056-agent-credentials-in-the-container.md)
- [Overview of generated files](../generated-project.md)
