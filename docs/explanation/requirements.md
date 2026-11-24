# Requirements traceability

> **Type:** explanation. Maps each requirement of the assignment to the part of the solution that fulfils it.

| Requirement | How it is met | Status |
|---|---|---|
| Configuration of new projects | `harness new`: templates per pack, `.harness.yaml`, automatic git, hooks, Docker and GitHub setup, final `check` | designed |
| Reproducible and isolated execution environment (sandbox, container or VM) | `Dockerfile`, `compose.yaml` and devcontainer; Maven Wrapper; `uv.lock` and `.python-version` for the harness | designed |
| Source code management and traceable process | GitHub Flow, pull requests, Conventional Commits enforced, agent commit trailers, SemVer, `harness_version` in each project | designed |
| Automated build, dependencies, tests and quality checks | Maven through `mvnw`; JUnit 5, AssertJ, JaCoCo thresholds; single `harness check` command | designed |
| Continuous integration and, where applicable, continuous delivery/deployment | GitHub Actions; continuous delivery through tags (artifact, checksums, provenance attestation when public); weekly dependency run. Continuous deployment does not apply to a command-line program | designed |
| Static analysis, quality rules and diagnostics | analysis profiles (Spotless, NullAway, Checkstyle, SpotBugs, Checker Framework, LiquidJava); Pydantic validation; `harness doctor`; logs; `--json` | designed |
| Documentation of usage, architecture, limitations and technical decisions | [README](../../README.md), [architecture](architecture.md), [limitations](limitations.md), [ADRs](adr/README.md), [reference](../reference/) | in progress |
| Support for a coding agent | `AGENTS.md`, `CLAUDE.md`, `.claude/`, `--json`, `harness task`, `--describe`, permissions and hooks for the agent | designed |
