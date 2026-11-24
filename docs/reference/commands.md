# Reference: commands

> **Status:** specification; the final syntax is whatever `harness --help` reports after implementation.

Every command accepts `--json` (structured output), `--verbose` and `--debug`. The log level can also be set with `HARNESS_LOG_LEVEL`.

## `harness new <name>`

Creates a project from a pack. Prompts for missing values unless `--no-input` is given.

| Option | Default | Description | ADR |
|---|---|---|---|
| `--lang <pack>` | prompted | language (pack) | [0008](../explanation/adr/0008-code-organisation.md) |
| `--package <package>` | derived from the name | Java package | [0029](../explanation/adr/0029-structure-of-the-generated-java-project.md) |
| `--license mit\|apache-2.0\|gpl-3.0\|none` | `none` | project licence | [0028](../explanation/adr/0028-licence-and-visibility.md) |
| `--analysis-profile basic\|recommended\|strict` | `recommended` | static analysis profile | [0040](../explanation/adr/0040-static-analysis-profiles.md) |
| `--analysis a,b,c` | — | individual analysis tools | [0039](../explanation/adr/0039-java-static-analysis-tools.md) |
| `--coverage-lines N`, `--coverage-branches N` | 80, 70 | coverage thresholds | [0036](../explanation/adr/0036-setting-coverage-thresholds-at-project-creation.md) |
| `--github` | off | creates a GitHub repository, pushes and protects `main` | [0016](../explanation/adr/0016-steps-of-harness-new.md) |
| `--describe "…"` | — | the agent creates the domain code (through `harness task`) | [0012](../explanation/adr/0012-role-of-the-llm-in-project-creation.md) |
| `--no-input` | — | never prompt | [0014](../explanation/adr/0014-interaction-model-of-harness-new.md) |
| `--no-git`, `--no-docker`, `--skip-check` | — | disable individual steps | [0016](../explanation/adr/0016-steps-of-harness-new.md) |

## `harness check`

Verifies the project inside the container. Independent steps all run; steps depending on a failed step are reported as `skipped`. Prints each step's duration and compares it with previous runs.

| Option | Description | ADR |
|---|---|---|
| `--fast` | fast steps only (used by the `pre-commit` hook) | [0044](../explanation/adr/0044-behaviour-of-harness-check.md) |
| `--step <name>` | a single step | [0044](../explanation/adr/0044-behaviour-of-harness-check.md) |

## `harness task "<description>"`

Orchestrates an agent task up to a pull request or a local branch. Unavailable without an agent.

| Option | Description | ADR |
|---|---|---|
| `--file <file>`, `--issue <N>` | alternative task sources | [0054](../explanation/adr/0054-headless-mode-and-task-input.md) |
| `--agent <name>` | adapter to use | [0053](../explanation/adr/0053-supported-agents.md) |
| `--max-attempts N` | attempt limit (default from `.harness.yaml`) | [0055](../explanation/adr/0055-attempt-limit-and-task-completion.md) |
| `--branch <branch>` | work on an existing branch | [0032](../explanation/adr/0032-policy-when-an-update-breaks-the-build.md) |
| `--list`, `--clean` | *(optional extension)* list and clean up tasks | [0055](../explanation/adr/0055-attempt-limit-and-task-completion.md) |

## `harness run -- <args>`

Builds and runs the project's program inside the container, using the run command declared in the pack's `pack.yaml`. Example: `harness run -- 12 15 18`. ([ADR-0072](../explanation/adr/0072-additional-commands.md))

## `harness shell`

Opens a shell inside the project container. ([ADR-0072](../explanation/adr/0072-additional-commands.md))

## `harness --version`

Prints the harness version. ([ADR-0072](../explanation/adr/0072-additional-commands.md))

## `harness clean`

*(Optional extension.)* Removes stopped containers, cache volumes and old logs after confirmation; the agent credentials volume is only removed after a separate, explicit confirmation. ([ADR-0072](../explanation/adr/0072-additional-commands.md))

## `harness doctor`

Diagnoses the system, project, Git, agent and resources, suggesting a fix for each failure. `--fix` *(optional extension)* applies safe fixes. ([ADR-0050](../explanation/adr/0050-checks-performed-by-harness-doctor.md))

## `harness regenerate [file]`

*(Optional extension.)* Regenerates stale generated blocks (currently the one in `AGENTS.md`), showing a diff and asking for confirmation. ([ADR-0059](../explanation/adr/0059-content-of-agents-md.md))

## `harness agent login`

Logs the agent in inside the container and stores the credentials in a dedicated volume. ([ADR-0056](../explanation/adr/0056-agent-credentials-in-the-container.md))

## `harness pack create <language>`

*(Extra.)* The agent drafts a pack for a new language, which is validated and reviewed by a person. ([ADR-0012](../explanation/adr/0012-role-of-the-llm-in-project-creation.md))
