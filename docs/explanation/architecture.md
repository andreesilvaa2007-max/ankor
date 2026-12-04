# Architecture

> **Type:** explanation ([Diátaxis](https://diataxis.fr/)). Structured after the relevant sections of [arc42](https://arc42.org/).
> **Status:** implemented (version 0.3.0); reflects the decisions in [`adr/`](adr/README.md).

## 1. Goals

The harness creates and maintains software projects with engineering practices already in place, and enables AI coding agents to work within those rules.

**Key requirements** (from the assignment; see [`requirements.md`](requirements.md)): configuration of new projects; reproducible, isolated environment; traceable process; automated build, tests and quality checks; CI/CD; static analysis and diagnostics; documentation; support for a coding agent.

**Quality goals**

| Priority | Goal | Meaning |
|---|---|---|
| 1 | Verifiability | whether a project is "good" is decided by one deterministic command, the same for people, hooks, CI and agents |
| 2 | Reproducibility | the same environment and versions on any machine |
| 3 | Agent safety | the agent cannot publish unverified work or change the rules that evaluate it |
| 4 | Extensibility | new languages and agents are added through configuration, without changing the core |

**Stakeholders:** developers creating and working on projects; AI coding agents; assessors; harness maintainers.

## 2. Context and scope

```mermaid
flowchart LR
    P([Developer]) -->|ankor new / check / task / doctor| H[Ankor]
    AG([Developer's agent]) -->|ankor check / task| H
    H -->|docker compose| D[(Project container)]
    D --> AI[Agent in headless mode]
    D --> MV[Build and analysis tools<br/>Maven + JDK, or uv + Python]
    H -->|git| G[(Local repository)]
    H -->|gh| GH[(GitHub: pull requests, CI, releases)]
    MV -->|dependencies| MC[(Maven Central, PyPI)]
    AI -->|API| LLM[(Model provider)]
```

**In scope:** generating projects from packs; verifying projects; orchestrating agent tasks; diagnosing the environment.
**Out of scope:** being an agent; deploying to servers (command-line projects use continuous delivery of artifacts).

## 3. Solution strategy

**Principles**

- **The LLM proposes, the harness verifies, a human approves.** Nothing produced by an agent reaches `main` without `ankor check` and human review.
- **One definition of "good":** `ankor check`, always run inside the container.
- **Configuration lives in the project:** `.ankor.yaml`, `Dockerfile`, `compose.yaml` and `mvnw` are versioned in each project.
- **Deterministic baseline, optional LLM:** templates guarantee an identical baseline; the LLM is only used in optional, verified steps.

**Technologies**

| Concern | Choice | ADR |
|---|---|---|
| Harness language | Python (`>=3.12`; exact version in `.python-version`) | [0004](adr/0004-implementation-language-of-the-harness.md), [0007](adr/0007-python-version.md) |
| Command line | Click; prompts with `click.prompt`; output with Rich | [0005](adr/0005-command-line-library.md), [0015](adr/0015-prompts-and-terminal-output.md) |
| Dependencies and installation | uv (`uv.lock`, `uv tool install`) | [0006](adr/0006-installation-and-dependency-management.md) |
| Configuration | YAML validated with Pydantic; exported JSON Schema | [0009](adr/0009-pack-configuration-format.md), [0010](adr/0010-pack-validation.md), [0061](adr/0061-documentation-of-generated-files.md) |
| Templates | Jinja2 for `*.j2` files | [0013](adr/0013-template-engine.md) |
| Environment | Docker, Compose and devcontainer | [0017](adr/0017-isolated-environment.md), [0020](adr/0020-docker-compose.md) |
| CI/CD | GitHub Actions with thin workflows; releases on GitHub and PyPI | [0045](adr/0045-ci-platform.md), [0046](adr/0046-ci-workflows-and-jobs.md), [0084](adr/0084-publishing-the-harness-on-pypi.md) |
| Documentation site | Zensical, published on GitHub Pages | [0083](adr/0083-documentation-site-built-with-zensical.md) |

## 4. Building block view

```mermaid
flowchart TB
    CLI[cli.py<br/>Click: arguments and options] --> CMD
    subgraph CMD[commands/]
        NEW[new] & CHECK[check] & RUN[run / shell] & TASK[task] & AGC[agent] & DOC[doctor]
    end
    CMD --> SVC
    CMD --> MOD
    subgraph SVC[services/ — the only code talking to external tools]
        GIT[git / github] & DOCK[docker] & AGT[agents / agent_settings] & PROT[protected_files] & TPL[templates] & PK[packs] & OUT[output / logs]
    end
    subgraph MOD[models/ — Pydantic]
        MP[Pack] & MC[ProjectConfig] & MA[AgentAdapter]
    end
    PK --> PACKS[(src/ankor/packs/&lt;language&gt;/<br/>pack.yaml + template/)]
    AGT --> AGENTS[(src/ankor/agents/&lt;name&gt;.yaml)]
```

| Block | Responsibility |
|---|---|
| `cli` | parses arguments and dispatches to a command; contains no logic |
| `commands` | logic of each command, using services |
| `services` | the only place that talks to each external tool; replaced by mocks in tests |
| `models` | validated formats of `pack.yaml`, `.ankor.yaml` and agent adapters |
| `src/ankor/packs/` | one folder per language (configuration and templates, no code), shipped as package data and discovered automatically ([ADR-0073](adr/0073-location-of-packs-in-the-installed-harness.md)) |
| `src/ankor/agents/` | one adapter per agent (headless command, installation, authentication, permissions) |

Commands and options: [`../reference/commands.md`](../reference/commands.md). Generated files: [`../reference/generated-project.md`](../reference/generated-project.md).

## 5. Cross-cutting concepts

### `ankor new` flow

```mermaid
flowchart LR
    A[arguments + prompts] --> B[validate pack] --> C[copy template<br/>Jinja2 for *.j2] --> D[write .ankor.yaml]
    D --> E[git init + commit] --> F[pre-commit install] --> G[docker build]
    G --> H{--github?}
    H -->|yes| I[gh repo create + push + protection]
    H -->|no| J
    I --> J[ankor check<br/>green baseline] --> K{--describe?}
    K -->|yes| L[ankor task]
```

A failing optional step is reported together with the manual fix; the project is never deleted.

### `ankor task` flow

```mermaid
sequenceDiagram
    participant P as Developer or agent (depth 0)
    participant H as Harness
    participant A as Agent (container, depth 1)
    P->>H: ankor task "…" / --file / --issue
    H->>H: branch agent/<task>; agent permissions and hooks
    loop until the check passes, or attempts, time or budget run out, or no progress
        H->>H: snapshot protected files
        H->>A: request (template) or only the errors (same session)
        A->>A: edits; PostToolUse hook: formatter (.git and .ankor read-only)
        A->>H: final answer with a commit message
        H->>H: restore protected files; commit with trailers
        H->>H: ankor check, from the host
    end
    H->>H: record in .ankor/tasks/
    alt developer present
        H->>P: diff + keep / discard / pull request
    else nobody present, GitHub configured
        H->>P: pull request (draft if check failed)
    else no GitHub
        H->>P: local branch + summary
    end
```

### Other concepts

- **Configuration in the project:** `.ankor.yaml` is each project's source of truth (coverage thresholds, analysis profile, agent); generated files derive from it when the project is created, and `ankor check` reads the thresholds and tools from it on every run.
- **Extensibility through configuration:** languages (`packs/`) and agents (`agents/`) are added as validated YAML.
- **Agent safety:** the agent's permissions are a first line of defence only; the boundary is on the host: `.git` and `.ankor` are read-only for the agent, Ankor makes the commits with Git hooks disabled, protected files are restored after every attempt and the check runs outside the agent's container ([ADR-0057](adr/0057-agent-permissions.md), [ADR-0080](adr/0080-verification-of-the-task-agent-from-the-host.md), [ADR-0081](adr/0081-security-boundary-of-the-task-agent.md)).
- **Diagnostics:** `ankor doctor`, per-run logs, `--verbose`/`--debug`, `--json` on every command.
- **Versioning and releases:** SemVer; the tag is the single source of the version; generated changelog; checksums and provenance attestation when public.

## 6. Architecture decisions

All decisions, with alternatives and their pros and cons, are recorded in [`adr/`](adr/README.md) using the MADR format.

## 7. Risks and technical debt

| Risk | Mitigation |
|---|---|
| Scope larger than the planned effort | layered construction; optional extensions (`regenerate`, `clean`, `pack create`, `profile`) marked as not implemented |
| The agent changing what verifies it | host-side boundary (ADR-0081); the agent's container still has network access, see [`limitations.md`](limitations.md) |
| LiquidJava exits with code 0 even on errors | the step fails on its output (`fail_if_output_matches`); reported upstream |
| Agent plan usage during testing | simulated agent in automated tests; one real task run by hand |
| Docker installed in other ways (snap, Docker Desktop, rootless) | clear errors and `ankor doctor` warnings; see [`limitations.md`](limitations.md) |
| New dependency releases breaking the harness | weekly CI run with latest and lowest versions |

Accepted limitations: [`limitations.md`](limitations.md).
