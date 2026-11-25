# `Dockerfile`

> **Status:** implemented. The example is shortened; the template in `src/ankor/packs/java/template/` is the full version.

## What it is

Recipe for the project's Docker image (what is installed).

## Purpose

Guarantees the same environment (Java 21, git, Node.js, agent) for people, CI and the agent.

## How it works

- `FROM eclipse-temurin:21-jdk`: Java 21 on Ubuntu (ADR-0018, ADR-0019).
- Git and Node.js are installed with `apt`; Claude Code with `npm`, at a pinned version (`ARG CLAUDE_CODE_VERSION`).
- A non-root user `dev` is created with the user and group ids passed as `USER_UID`/`USER_GID` (from `ANKOR_UID`/`ANKOR_GID` in `compose.yaml`), so files written in the mounted project belong to the person running Ankor. The base image's `ubuntu` user (id 1000) is removed first.
- `CLAUDE_CONFIG_DIR=/home/dev/.claude` keeps the agent login in a Docker volume (ADR-0056); `DISABLE_AUTOUPDATER=1` because the version is pinned.
- Nothing is copied into the image: the project is mounted at `/workspace` when the container runs, which is why `.dockerignore` excludes everything.

## Example

```dockerfile
FROM eclipse-temurin:21-jdk
ARG USER_UID=1000
ARG USER_GID=1000
ARG CLAUDE_CODE_VERSION=2.1.331
RUN apt-get update \
 && apt-get install --yes --no-install-recommends git nodejs npm \
 && rm -rf /var/lib/apt/lists/*
RUN npm install --global "@anthropic-ai/claude-code@${CLAUDE_CODE_VERSION}"
RUN (userdel --remove ubuntu 2>/dev/null || true) \
 && (getent group "${USER_GID}" >/dev/null || groupadd --gid "${USER_GID}" dev) \
 && useradd --create-home --uid "${USER_UID}" --gid "${USER_GID}" --shell /bin/bash dev
USER dev
ENV CLAUDE_CONFIG_DIR=/home/dev/.claude DISABLE_AUTOUPDATER=1
RUN mkdir -p /home/dev/.m2 /home/dev/.claude
WORKDIR /workspace
```

## Ownership

- **Edited after generation by:** The team.
- **May the `ankor task` agent change it?** No; required changes are described in the pull request.

## See also

- [ADR-0018](../../explanation/adr/0018-base-image.md)
- [ADR-0065](../../explanation/adr/0065-agent-access-to-environment-configuration.md)
- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/) (official documentation)
- [Overview of generated files](../generated-project.md)
