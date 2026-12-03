# `compose.yaml`

> **Status:** implemented. The example is shortened; the template in `src/ankor/packs/java/template/` is the full version.

## What it is

Run configuration of the project container (Docker Compose).

## Purpose

Declares in the project how the container runs: mounted folder, Maven cache, limits and agent credentials.

## How it works

- One service, `app`, built from the `Dockerfile`; Ankor runs `docker compose run --rm app <command>` (ADR-0020).
- Volumes: the project folder at `/workspace` (long form with `create_host_path: false`, so a Docker that cannot see the folder stops with an error instead of mounting an empty one), `maven-cache` for downloaded dependencies and `agent-auth` for the Claude Code login (ADR-0056).
- `env_file` reads an optional, Git-ignored `.env` with a subscription token.
- Limits: 4 GB of memory and 2 CPUs.
- `ANKOR_UID`/`ANKOR_GID` come from the environment Ankor passes to every `docker compose` command (the ids of whoever runs it) or, when Compose is run by hand, from the project's `.env`; 1000 is only the last fallback.

## Example

```yaml
services:
  app:
    build:
      context: .
      args:
        USER_UID: ${ANKOR_UID:-1000}
        USER_GID: ${ANKOR_GID:-1000}
    image: ankor-notas
    working_dir: /workspace
    volumes:
      - type: bind
        source: .
        target: /workspace
        bind:
          create_host_path: false
      - maven-cache:/home/dev/.m2
      - agent-auth:/home/dev/.claude
    env_file:
      - path: .env
        required: false
    mem_limit: 4g
    cpus: 2
volumes:
  maven-cache:
  agent-auth:
```

## Ownership

- **Edited after generation by:** The team.
- **May the `ankor task` agent change it?** No; required changes are described in the pull request.

## See also

- [ADR-0020](../../explanation/adr/0020-docker-compose.md)
- [ADR-0047](../../explanation/adr/0047-ci-caching.md)
- [ADR-0056](../../explanation/adr/0056-agent-credentials-in-the-container.md)
- [ADR-0065](../../explanation/adr/0065-agent-access-to-environment-configuration.md)
- [Compose file reference](https://docs.docker.com/reference/compose-file/) (official documentation)
- [Overview of generated files](../generated-project.md)
