# Ankor

> Creates software projects with engineering practices already in place, and lets AI coding agents work within those rules.

**Ankor** is a software engineering harness: a command-line tool (`ankor`) that generates projects with a reproducible container environment, build, tests, static analysis, Git hooks, CI/CD and agent instructions — and that verifies, always in the same way, whether a project is in good shape. Coding agents (Claude Code and others) use the harness to verify their own work, and the harness can orchestrate a complete agent task up to a pull request for human review.

> **The LLM proposes, the harness verifies, a human approves.**

Developed for the Software Engineering Practices course (Práticas de Engenharia de Software) at the Faculty of Sciences, University of Lisbon (2026/2027).

> **Status:** design phase. Decisions are recorded in [`docs/explanation/adr/`](docs/explanation/adr/README.md); implementation has not started yet ([roadmap](docs/roadmap.md)).

## Table of contents

- [Background](#background)
- [Install](#install)
- [Usage](#usage)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [License](#license)

## Background

The name comes from *anchor*: an anchor keeps a ship from drifting with the current. Ankor keeps a project from drifting — in quality, versions and conventions — even while an AI agent makes fast changes, and `ankor check` is the fixed reference every change is measured against.

A *harness* is the scaffolding around a project: everything that is not business logic but ensures the code is built, tested and verified the same way every time — by a developer, by CI or by an agent. At its centre is a single command, `ankor check`, which decides whether the project is in good shape and always runs inside the same container.

A generated project (Java pack) includes:

- a container environment (`Dockerfile`, `compose.yaml`, devcontainer);
- Maven with the Maven Wrapper, JUnit 5, AssertJ and JaCoCo coverage thresholds;
- static analysis profiles (Spotless, NullAway, Checkstyle, SpotBugs, Checker Framework, LiquidJava);
- Git hooks, Conventional Commits, GitHub Flow and SemVer;
- CI and continuous delivery on GitHub Actions, with Dependabot;
- `AGENTS.md`, `CLAUDE.md` and agent configuration.

## Install

*To be completed with the first release (`v0.1.0`).* Expected requirements: Git, Docker and [uv](https://docs.astral.sh/uv/).

```sh
uv tool install .        # from a checkout of this repository (e.g. the submitted archive)
```

## Usage

```sh
ankor new notas --lang java                 # create a configured Java project
cd notas
ankor check                                 # verify the project inside the container
ankor task "add the average calculation"    # an agent completes the task → check → pull request
ankor doctor                                # diagnose the environment and the project
```

All commands: [`docs/reference/commands.md`](docs/reference/commands.md).

## Documentation

The documentation follows [Diátaxis](https://diataxis.fr/) — index in [`docs/README.md`](docs/README.md):

- **Tutorial:** [your first project](docs/tutorial/README.md)
- **How-to guides:** [list](docs/how-to/README.md)
- **Reference:** [commands](docs/reference/commands.md), [`.ankor.yaml`](docs/reference/ankor-yaml.md), [generated files](docs/reference/generated-project.md)
- **Explanation:** [architecture](docs/explanation/architecture.md), [requirements](docs/explanation/requirements.md), [limitations](docs/explanation/limitations.md), [decisions (ADRs)](docs/explanation/adr/README.md)

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the development environment, workflow and conventions. In short:

- GitHub Flow: short-lived branches (`feat/`, `fix/`, `docs/`, `ci/`…) from `main`; code enters through pull requests with green CI and review.
- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/).
- New or revised technical decisions → a new ADR in [`docs/explanation/adr/`](docs/explanation/adr/README.md), using the [MADR template](docs/explanation/adr/template.md).

## License

[Apache License 2.0](LICENSE) © 2026 André Gonçalves and João Pires. Anyone redistributing this software, modified or not, must retain the [`NOTICE`](NOTICE) file.
