# Known limitations

> **Type:** explanation. Limitations accepted deliberately, each with the step that would follow in a production project.

## Agent isolation

The task agent runs in the project's container, with the project folder mounted read-write and `.git` and `.ankor` read-only. After each attempt Ankor restores every protected file (container configuration, Git data, CI, agent instructions) before running anything on the host, makes the commit itself with Git hooks disabled, and runs `ankor check` from the host ([ADR-0080](adr/0080-verification-of-the-task-agent-from-the-host.md), [ADR-0081](adr/0081-security-boundary-of-the-task-agent.md)). The container still has network access, because the agent needs its API and the build downloads dependencies, so a manipulated agent (prompt injection) could send the project's files elsewhere. Containers also share the host kernel.

**Rationale:** for an academic project, a container with a host-side boundary is enough; the remaining risk is documented.
**Next step:** a hardened container for the agent built from the same image (no credentials, restricted network, no root, no access to the host Docker socket), or a virtual machine for full isolation.

## Differences of the Python pack

The Python pack has the same commands, profiles and GitHub files as the Java pack ([ADR-0082](adr/0082-content-of-the-python-pack.md)), with two differences. coverage.py counts lines and branches together, so `coverage.branches` in `.ankor.yaml` has no effect. `ankor new` runs `uv lock` on the computer before the first commit, so uv must be installed there (it is also how Ankor is installed).

## Docker setups

Ankor is tested with Docker Engine installed from the distribution's or Docker's packages, used by a normal user in the `docker` group. Other setups behave differently:

- **Docker from snap or Docker Desktop** only sees some folders (snap: non-hidden folders in your home; Docker Desktop: the folders shared in its settings). Generated projects mount the project folder with `create_host_path: false`, so Docker stops with "bind source path does not exist" and Ankor explains it, instead of mounting an empty folder. Projects created before 0.3.0 use the short form `- .:/workspace`, which mounts an empty folder silently; replace it with the long form of a newer `compose.yaml`.
- **Running `ankor` as root** (for example with `sudo`) is refused: the container user takes the caller's ids, and id 0 already belongs to root in the image.
- **Debian 12** packages no Docker Compose v2; Docker's own packages are needed.
- **Rootless Docker** maps the container's `dev` user to another id on the host, so files may not belong to you, and **SELinux** (Fedora, RHEL) may deny the container the project folder unless it is relabelled (`:z`). Neither is tested; `ankor doctor` warns about both.

## Young documentation tool

The documentation site is built with Zensical 0.1.x ([ADR-0083](adr/0083-documentation-site-built-with-zensical.md)), whose options may still change. The documentation stays plain Markdown, which GitHub renders on its own, so the site can be rebuilt with another tool without touching the pages.

## LLM steps are not reproducible

`ankor task`, `ankor new --describe` and `ankor pack create` depend on an LLM and do not produce the same result twice. They are optional, verified by `ankor check` and reviewed by a person before reaching `main` ([ADR-0012](adr/0012-role-of-the-llm-in-project-creation.md)).

## Minimum-only dependency constraints

A new dependency release can break the harness until the weekly CI run detects it ([ADR-0011](adr/0011-dependency-version-constraints-for-users.md)).

## Java fixed at version 21

The template has no Java version option; projects that need another version edit their own `Dockerfile` and `pom.xml` ([ADR-0019](adr/0019-configurable-java-version.md)).

## Branch protection on private repositories

`ankor new --github` configures protection of `main`; on private repositories this may require a paid GitHub plan ([ADR-0016](adr/0016-steps-of-ankor-new.md)).

## Tests changed by agents

An agent can "fix" a failing test by deleting or weakening it, turning `ankor check` green. There is no automatic protection yet; it relies on human review of the pull request ([ADR-0034](adr/0034-who-writes-the-tests.md)).

**Next step:** make `check` fail when the agent changes or deletes existing tests, with an explicit `--allow-test-changes` exception highlighted in the pull request.

## No mutation testing

Test quality is measured only through coverage, which does not detect tests without meaningful assertions ([ADR-0037](adr/0037-mutation-testing.md)).

**Next step:** incremental PIT in pull request CI, with a threshold configurable in `.ankor.yaml`.

## Untested agents

Only Claude Code is tested. The Codex and OpenCode adapters are examples and may not work ([ADR-0053](adr/0053-supported-agents.md)).
