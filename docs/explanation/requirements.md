# Requirements traceability

> **Type:** explanation. Maps each requirement of the assignment to the part of the solution that fulfils it.

| Requirement | How it is met | Status |
|---|---|---|
| Configuration of new projects | `ankor new`: templates per pack, `.ankor.yaml`, automatic git, hooks, Docker and GitHub setup, final `check` | implemented |
| Reproducible and isolated execution environment (sandbox, container or VM) | `Dockerfile`, `compose.yaml` and devcontainer; Maven Wrapper; `uv.lock` and `.python-version` for the harness | implemented |
| Source code management and traceable process | GitHub Flow, pull requests, Conventional Commits enforced, agent commit trailers, SemVer, `ankor_version` in each project | implemented |
| Automated build, dependencies, tests and quality checks | Java: Maven through `mvnw`, JUnit 5, AssertJ, JaCoCo thresholds; Python: uv with `uv.lock`, pytest, coverage.py; a single `ankor check` command for both | implemented |
| Continuous integration and, where applicable, continuous delivery/deployment | GitHub Actions; continuous delivery through tags (artifact, checksums, provenance attestation when public); weekly dependency run. Continuous deployment does not apply to a command-line program | implemented |
| Static analysis, quality rules and diagnostics | analysis profiles (Spotless, NullAway, Checkstyle, SpotBugs, Checker Framework, LiquidJava); Pydantic validation; `ankor doctor`; logs; `--json` | implemented |
| Documentation of usage, architecture, limitations and technical decisions | [README](https://github.com/andreesilvaa2007-max/ankor/blob/main/README.md), [architecture](architecture.md), [limitations](limitations.md), [ADRs](adr/README.md), [reference](../reference/commands.md) | implemented |
| Support for a coding agent | `AGENTS.md`, `CLAUDE.md`, `.claude/`, `--json`, `ankor task`, `--describe`, permissions and hooks for the agent | implemented |
