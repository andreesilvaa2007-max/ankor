# Reference: files of a generated project

> **Status:** implemented; options not implemented yet are marked.

The tables describe the Java pack; [the Python pack](#python-pack) generates the same files except for the build ones. Detailed page for each file (what it is, purpose, example): [`files/`](files/README.md). For each file below: where it comes from, who edits it after generation, and whether the `ankor task` agent may change it ([ADR-0057](../explanation/adr/0057-agent-permissions.md), [ADR-0065](../explanation/adr/0065-agent-access-to-environment-configuration.md)).

**Origin:** *template* = rendered with Jinja2 from a `*.j2` file using `.ankor.yaml`; *copy* = copied unchanged; *generated* = created by a command at another time.

## Harness and agent configuration

| File | Origin | Purpose | Edited by | Agent may change | ADR |
|---|---|---|---|---|---|
| [`.ankor.yaml`](files/ankor-yaml.md) | template | project configuration ([format](ankor-yaml.md)) | team | no | [0014](../explanation/adr/0014-interaction-model-of-ankor-new.md) |
| [`AGENTS.md`](files/agents-md.md) | template | instructions for any agent | generated block: harness; "Project notes": team | no | [0059](../explanation/adr/0059-content-of-agents-md.md) |
| [`CLAUDE.md`](files/claude-md.md) | copy | imports `AGENTS.md` | nobody | no | [0023](../explanation/adr/0023-how-agents-discover-and-use-the-harness.md) |
| [`.claude/`](files/claude-dir.md) | copy | Claude Code commands and skills | team | no | [0023](../explanation/adr/0023-how-agents-discover-and-use-the-harness.md) |
| [`.ankor/prompts/task.md.j2`](files/ankor-prompts.md) | copy | template of the request sent to the agent | team | no | [0054](../explanation/adr/0054-headless-mode-and-task-input.md) |
| [`.ankor/agent-settings.json`](files/ankor-agent-settings.md) | generated (each task) | agent permissions and hooks | nobody | no | [0057](../explanation/adr/0057-agent-permissions.md), [0058](../explanation/adr/0058-claude-code-hooks.md) |
| [`.ankor/logs/`, `tasks/`, `profiles/`](files/ankor-generated-folders.md) | generated | logs and task records | nobody | — | [0051](../explanation/adr/0051-logging-verbose-and-debug-modes.md), [0060](../explanation/adr/0060-agent-task-records.md) |

## Environment

| File | Origin | Purpose | Edited by | Agent may change | ADR |
|---|---|---|---|---|---|
| [`Dockerfile`](files/dockerfile.md) | template | project image | team | no | [0018](../explanation/adr/0018-base-image.md), [0065](../explanation/adr/0065-agent-access-to-environment-configuration.md) |
| [`compose.yaml`](files/compose-yaml.md) | template | run configuration | team | no | [0020](../explanation/adr/0020-docker-compose.md), [0065](../explanation/adr/0065-agent-access-to-environment-configuration.md) |
| [`.devcontainer/devcontainer.json`](files/devcontainer-json.md) | template | editor inside the container | team | no | [0017](../explanation/adr/0017-isolated-environment.md), [0065](../explanation/adr/0065-agent-access-to-environment-configuration.md) |
| [`.env`](files/env.md) | — (optional, created by the user) | agent token | user | no (reading denied) | [0056](../explanation/adr/0056-agent-credentials-in-the-container.md) |

## Build, code and tests

| File | Origin | Purpose | Edited by | Agent may change | ADR |
|---|---|---|---|---|---|
| [`pom.xml`](files/pom-xml.md) | template | Maven build; plugins from `analysis.tools`; `${revision}`; `${coverage.*}` | team | yes | [0029](../explanation/adr/0029-structure-of-the-generated-java-project.md), [0048](../explanation/adr/0048-releases-of-generated-projects.md) |
| [`mvnw`, `mvnw.cmd`, `.mvn/wrapper/`](files/maven-wrapper.md) | copy | pinned Maven version | nobody | yes | [0018](../explanation/adr/0018-base-image.md) |
| `src/main/java/<package>/<Name>.java` | template | starting point named after the project (`gestor-de-notas` → `GestorDeNotas`); to be renamed, changed or deleted | team or agent | yes | [0029](../explanation/adr/0029-structure-of-the-generated-java-project.md) |
| `src/test/java/<package>/<Name>Test.java` | template | test of the starting point; replaced together with it | team or agent | yes | [0033](../explanation/adr/0033-java-test-framework-and-libraries.md) |
| [`config/checkstyle.xml`](files/checkstyle-xml.md) | copy | team coding conventions (no formatting rules) | team | yes | [0041](../explanation/adr/0041-tool-conflicts-and-tested-combinations.md) |

## Process, CI and documentation

| File | Origin | Purpose | Edited by | Agent may change | ADR |
|---|---|---|---|---|---|
| [`.pre-commit-config.yaml`](files/pre-commit-config.md) | template | Git hooks from `analysis.tools` | team | yes | [0043](../explanation/adr/0043-pre-commit-hooks.md) |
| [`.github/workflows/ci.yml`, `release.yml`](files/workflows.md) | template | CI and releases | team | no | [0046](../explanation/adr/0046-ci-workflows-and-jobs.md), [0048](../explanation/adr/0048-releases-of-generated-projects.md) |
| [`.github/dependabot.yml`](files/dependabot-yml.md) | copy | dependency updates | team | no | [0031](../explanation/adr/0031-dependency-updates.md) |
| [`.github/pull_request_template.md`, `ISSUE_TEMPLATE/`](files/templates-pr-issues.md) | copy | pull request and issue templates | team | no | [0027](../explanation/adr/0027-pull-request-and-issue-templates.md) |
| [`LICENSE`](files/license.md) | template (only if a licence is chosen) | project licence | team | yes | [0028](../explanation/adr/0028-licence-and-visibility.md) |
| [`README.md`](files/readme.md) | template | project documentation | team | yes | [0063](../explanation/adr/0063-readme-template.md) |
| [`CHANGELOG.md`](files/changelog.md) | generated (git-cliff, each release) | changelog | nobody | yes | [0026](../explanation/adr/0026-changelog.md) |
| [`docs/adr/`](files/docs-adr.md) | template | the project's own ADRs (MADR) | team | yes | [0062](../explanation/adr/0062-adr-template.md) |
| [`.gitignore`](files/gitignore.md) | copy | ignores `target/`, `.env` and generated `.ankor/` folders | team | yes | — |

> **Note:** only the generated subfolders of `.ankor/` are ignored, not the whole folder, because `.ankor/prompts/` is versioned.

## Python pack

`ankor new --lang python` generates the same harness, environment, process and documentation files as the Java pack ([ADR-0082](../explanation/adr/0082-content-of-the-python-pack.md)), with these differences:

| File | Origin | Purpose | Edited by | Agent may change |
|---|---|---|---|---|
| `pyproject.toml` | template, based on `uv init --package` | project, command, dependencies, development tools of `analysis.tools` and their settings | team | yes |
| `uv.lock` | generated (`uv lock`, before the first commit) | exact versions of every package | uv (`uv add`, `uv remove`) | yes |
| `.python-version` | copy | Python version uv uses (3.12) | team | yes |
| `src/<module>/__init__.py` | template | starting point; the module is the project name with `_` (`gestor-de-notas` → `gestor_de_notas`); to be renamed, changed or deleted | team or agent | yes |
| `tests/test_<module>.py` | template | test of the starting point; replaced together with it | team or agent | yes |

In the environment files, the `Dockerfile` starts from `python:3.12-slim` and copies uv from its official image, and `compose.yaml` keeps the virtual environment and the uv cache in Docker volumes. The CI caches the uv cache, the release publishes the wheel and the source archive, Dependabot updates the `uv` ecosystem, and the fast Git hook runs on Python files. There is no Maven Wrapper and no `config/checkstyle.xml`.

| Profile | Steps of `ankor check` |
|---|---|
| `basic` | `format` and `lint` (ruff), `tests` (pytest), `coverage` |
| `recommended` | `basic` plus `types` (mypy, strict mode) |
| `strict` | `recommended` plus `security` (bandit) |
