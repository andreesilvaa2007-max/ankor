# Reference: `.harness.yaml`

> **Status:** specification. The final format is defined by the Pydantic model `ProjectConfig` (`src/harness/models/`); this page will be generated from its JSON Schema ([ADR-0061](../explanation/adr/0061-documentation-of-generated-files.md)).

`.harness.yaml` sits at the root of every generated project and is committed to Git. `harness new` writes it with the choices made at creation time; `check`, `task` and `doctor` read it. It records how the project was created and configures its behaviour.

## Example

```yaml
# yaml-language-server: $schema=https://…/harness-yaml.schema.json
harness_version: 0.3.0          # harness version that generated the project
created_at: 2026-11-24T15:30:00Z

project:
  name: notas
  package: pt.ulisboa.fc.notas

pack: java
license: none                   # mit | apache-2.0 | gpl-3.0 | none

analysis:
  profile: recommended          # basic | recommended | strict | custom
  tools: [spotless, nullaway, checkstyle, spotbugs]

coverage:
  lines: 80                     # minimum line coverage (%)
  branches: 70                  # minimum branch coverage (%)

agent:
  name: claude                  # adapter in agents/<name>.yaml
  max_attempts: 3
  limits:
    attempt_timeout_minutes: 10
    max_turns: 30
    task_timeout_minutes: 30
    max_cost_usd: null          # default set after measuring a typical task

github:
  enabled: true
  repo: owner/notas
```

## Fields

| Field | Type | Set by | Used by | Editable by hand | ADR |
|---|---|---|---|---|---|
| `harness_version` | string (SemVer) | `harness new` | `doctor` (version warning), `regenerate` | no | [0025](../explanation/adr/0025-versioning.md) |
| `created_at` | ISO 8601 timestamp | `harness new` | traceability | no | [0014](../explanation/adr/0014-interaction-model-of-harness-new.md) |
| `project.name` | string | `harness new <name>` | templates (`artifactId`, README, `AGENTS.md`) | not recommended | [0029](../explanation/adr/0029-structure-of-the-generated-java-project.md) |
| `project.package` | string (Java package) | `--package` or prompt | templates (`groupId`, folders) | not recommended | [0029](../explanation/adr/0029-structure-of-the-generated-java-project.md) |
| `pack` | string | `--lang` or prompt | every command (selects the pack) | no | [0008](../explanation/adr/0008-code-organisation.md) |
| `license` | `mit` \| `apache-2.0` \| `gpl-3.0` \| `none` | `--license` or prompt (default `none`) | templates (`LICENSE`, `pom.xml`, README) | not recommended | [0028](../explanation/adr/0028-licence-and-visibility.md) |
| `analysis.profile` | `basic` \| `recommended` \| `strict` \| `custom` | `--analysis-profile` or prompt (default `recommended`); `custom` when `--analysis` is used | `check`, templates (`pom.xml`, pre-commit, `AGENTS.md`) | yes, followed by regeneration | [0040](../explanation/adr/0040-static-analysis-profiles.md) |
| `analysis.tools` | list | derived from the profile or `--analysis` | same as above | yes, followed by regeneration | [0039](../explanation/adr/0039-java-static-analysis-tools.md) |
| `coverage.lines` | integer 0–100 | `--coverage-lines` or prompt | `check` (passed to Maven with `-D`), `AGENTS.md` | yes | [0035](../explanation/adr/0035-test-coverage.md), [0036](../explanation/adr/0036-setting-coverage-thresholds-at-project-creation.md) |
| `coverage.branches` | integer 0–100 | `--coverage-branches` or prompt | same as above | yes | [0035](../explanation/adr/0035-test-coverage.md) |
| `agent.name` | string | harness default | `task` (selects the adapter) | yes | [0053](../explanation/adr/0053-supported-agents.md) |
| `agent.max_attempts` | integer ≥ 1 | default 3 | `task` | yes | [0055](../explanation/adr/0055-attempt-limit-and-task-completion.md) |
| `agent.limits.*` | `attempt_timeout_minutes`, `max_turns`, `task_timeout_minutes`, `max_cost_usd` | harness defaults; `--timeout`, `--max-turns`, `--task-timeout`, `--max-cost` | `task` | yes | [0068](../explanation/adr/0068-time-and-cost-limits-per-task.md) |
| `github.enabled`, `github.repo` | boolean, `owner/name` | `--github` | `new`, `task` (pull requests), `doctor` | yes | [0016](../explanation/adr/0016-steps-of-harness-new.md) |

## Rules

- The file is validated with Pydantic whenever a command reads it; a missing or invalid field produces a clear error naming the field.
- The `harness task` agent may not modify it ([ADR-0057](../explanation/adr/0057-agent-permissions.md)).
- Changing fields that drive generated files (for example `analysis.*`) leaves those files stale until they are regenerated; `harness doctor` warns about `AGENTS.md` ([ADR-0059](../explanation/adr/0059-content-of-agents-md.md)).
