# Reference: commands

> **Status:** implemented; options not implemented yet are marked.

Every command accepts `--json` (structured output), `--verbose` and `--debug`. The log level can also be set with `ANKOR_LOG_LEVEL`.

## `ankor new <name>`

Creates a project from a pack. Prompts for missing values unless `--no-input` is given. Steps: files, `.env` with the user's ids, Git repository with a first commit, Git hooks (pre-commit), the project's image (`docker compose build`) and a first `ankor check`. A failing step is reported with how to do it by hand and the project is kept; the exit code is then 1.

| Option | Default | Description | ADR |
|---|---|---|---|
| `--lang java\|python` | prompted (`java` with `--no-input`) | language (pack) | [0008](../explanation/adr/0008-code-organisation.md) |
| `--package <package>` | `io.github.<github-user>.<name>` (the user from the GitHub noreply email or `gh`; otherwise `com.example.<name>`) | Java package (Java pack only) | [0029](../explanation/adr/0029-structure-of-the-generated-java-project.md) |
| `--license mit\|apache-2.0\|gpl-3.0\|none` | `none` | project licence | [0028](../explanation/adr/0028-licence-and-visibility.md) |
| `--analysis-profile basic\|recommended\|strict` | `recommended` | static analysis profile | [0040](../explanation/adr/0040-static-analysis-profiles.md) |
| `--analysis a,b,c` | — | individual analysis tools | [0039](../explanation/adr/0039-java-static-analysis-tools.md) |
| `--coverage-lines N`, `--coverage-branches N` | 80, 70 | coverage thresholds (the Python pack only uses `--coverage-lines`) | [0036](../explanation/adr/0036-setting-coverage-thresholds-at-project-creation.md) |
| `--github` | off | creates a **private** GitHub repository with the GitHub CLI (`gh`, logged in as the user), records it in `.ankor.yaml` before the first commit, pushes `main` and protects it (pull requests and a passing `check` CI job; no required approval). On a free plan, private repositories cannot be protected: a warning is shown | [0016](../explanation/adr/0016-steps-of-ankor-new.md) |
| `--public` | off | with `--github`: the repository is public | [0016](../explanation/adr/0016-steps-of-ankor-new.md) |
| `--describe "…"` | — | after a green first check, the project's agent writes the described program through an ordinary `ankor task` and replaces the starting point; skipped, with the commands to run by hand, when the agent is not logged in (`ankor agent login`) | [0012](../explanation/adr/0012-role-of-the-llm-in-project-creation.md) |
| `--no-input` | — | never prompt | [0014](../explanation/adr/0014-interaction-model-of-ankor-new.md) |
| `--no-git`, `--no-docker`, `--skip-check` | — | disable individual steps | [0016](../explanation/adr/0016-steps-of-ankor-new.md) |

## `ankor check`

Verifies the project inside the container. Works from any folder inside the project (it looks for the nearest `.ankor.yaml` going up). Runs the steps of the pack's `pack.yaml` whose analysis tool is enabled in `.ankor.yaml`, in an order that respects their `needs`; independent steps all run, and steps depending on a failed step are reported as `skipped`. Prints each step's duration and, for a failed step, the errors it could read (file, line, message) or the last meaningful lines of the output. The whole output of every step is kept in `.ankor/logs/<time>-check.log`. Exit code: 0 when every step passed, 1 otherwise.

A step also fails when its output matches its `fail_if_output_matches` pattern, even with exit code 0 (LiquidJava). Coverage thresholds reach the build through the placeholders `{coverage.lines}` and `{coverage.branches}` in step commands, replaced with the values of `.ankor.yaml`.

Not yet implemented: comparing durations with previous runs.

| Option | Description | ADR |
|---|---|---|
| `--fast` | fast steps only (used by the `pre-commit` hook) | [0044](../explanation/adr/0044-behaviour-of-ankor-check.md) |
| `--step <name>` | a single step | [0044](../explanation/adr/0044-behaviour-of-ankor-check.md) |

## `ankor task "<description>"`

Lets the project's agent do a task and verifies it. The working tree must be clean. Ankor creates the branch `agent/<id>` (or uses `--branch`), writes the agent's permissions to `.ankor/agent-settings.json`, renders the request from `.ankor/prompts/task.md.j2` and runs attempts: the agent works in the project's container with `.git` read-only, a time limit and a turn limit; Ankor restores any protected file it changed, commits the changes and runs `ankor check` from the host. The commit message is the one the agent ends its answer with, in a ```` ```commit ```` block; Ankor uses it only when its first line follows Conventional Commits and fits in 72 characters, drops any trailers the agent wrote, and otherwise uses `chore(task): attempt N of "<request>"`. Ankor adds the trailers `Ankor-Task`, `Ankor-Attempt` and `Agent`. If the check fails, the next attempt continues the same session with only the errors. The task stops when the check passes, when the attempts or the time or the cost budget run out, or when the errors repeat. Everything is recorded in `.ankor/tasks/<id>/`. At the end: with a person at the terminal, Ankor shows the changes and asks whether to keep the branch, discard it or open a pull request; without one, it opens a pull request (a draft if the check failed) when the project has GitHub, or keeps the branch. Requires `ankor agent login` once per project. ([ADR-0055](../explanation/adr/0055-attempt-limit-and-task-completion.md), [ADR-0080](../explanation/adr/0080-verification-of-the-task-agent-from-the-host.md), [ADR-0081](../explanation/adr/0081-security-boundary-of-the-task-agent.md))

| Option | Description | ADR |
|---|---|---|
| `--file <file>`, `--issue <N>` | alternative task sources | [0054](../explanation/adr/0054-headless-mode-and-task-input.md) |
| `--agent <name>` | adapter to use | [0053](../explanation/adr/0053-supported-agents.md) |
| `--max-attempts N` | attempt limit (default from `.ankor.yaml`) | [0055](../explanation/adr/0055-attempt-limit-and-task-completion.md) |
| `--branch <branch>` | work on an existing branch | [0032](../explanation/adr/0032-policy-when-an-update-breaks-the-build.md) |
| `--list`, `--clean` | *(optional extension, not implemented)* list and clean up tasks | [0055](../explanation/adr/0055-attempt-limit-and-task-completion.md) |

## `ankor agent login`, `ankor agent status`

Log the project's agent in inside its container (once per project; the credentials stay in the project's `agent-auth` Docker volume, never in the user's `~/.claude`), and show whether it is logged in. ([ADR-0056](../explanation/adr/0056-agent-credentials-in-the-container.md))

## `ankor run -- <args>`

Builds and runs the project's program inside the container, using `run.build` and `run.command` from the pack's `pack.yaml`. The build's output is shown only if it fails (with file and line, as in `ankor check`); the program then runs attached to the terminal, with the arguments after `--` appended. The exit code is the program's. Java pack: `./mvnw -Drevision=dev package dependency:copy-dependencies …`, then `java -jar target/<name>-dev.jar <args>`. Example: `ankor run -- 12 15 18`. ([ADR-0072](../explanation/adr/0072-additional-commands.md))

## `ankor shell`

Opens `bash` inside the project container, as the `dev` user in `/workspace` (the project folder), with the same tools `ankor check` uses. Leave it with `exit`. Changes in `/workspace` are the project's files; anything else is lost when the container is removed. ([ADR-0072](../explanation/adr/0072-additional-commands.md))

## `ankor --version`

Prints the harness version. ([ADR-0072](../explanation/adr/0072-additional-commands.md))

## `ankor clean`

*(Optional extension, not implemented.)* Removes stopped containers, cache volumes and old logs after confirmation; the agent credentials volume is only removed after a separate, explicit confirmation. ([ADR-0072](../explanation/adr/0072-additional-commands.md))

## `ankor doctor`

Diagnoses, in groups: **system** (Docker installed and running, Docker Compose, Git, uv, and the GitHub CLI, which only fails when the project uses GitHub), **project** when run inside one (`.ankor.yaml` valid, Ankor version compared with the one that created the project, image built), **git** (repository, hooks, `origin` remote, uncommitted changes), **resources** (free disk, memory) and, only with `--agent`, the **agent** (logged in inside the container; a missing login is a warning). Without `--agent`, `ankor doctor` only reads: it never starts the project's container, whose `compose.yaml` may come from someone else's repository. Remote addresses are shown without credentials. Each finding is `ok`, `warning` or `failed` with the fix to apply; the exit code is 1 only when a check failed. `--fix` *(optional extension, not implemented)* would apply safe fixes. ([ADR-0050](../explanation/adr/0050-checks-performed-by-ankor-doctor.md))

## `ankor regenerate [file]`

*(Optional extension, not implemented.)* Regenerates stale generated blocks (currently the one in `AGENTS.md`), showing a diff and asking for confirmation. ([ADR-0059](../explanation/adr/0059-content-of-agents-md.md))

## `ankor pack create <language>`

*(Extra, not implemented.)* The agent drafts a pack for a new language, which is validated and reviewed by a person. ([ADR-0012](../explanation/adr/0012-role-of-the-llm-in-project-creation.md))
