# Ankor

> Creates software projects with engineering practices already in place, and lets AI coding agents work within those rules.

Ankor is a command-line tool (`ankor`) that generates projects with a container environment, build, tests, static analysis, Git hooks, CI/CD and instructions for coding agents. Its central command, `ankor check`, verifies a project the same way every time, whether a developer, CI or an agent runs it. Ankor can also hand a task to a coding agent (Claude Code), verify the agent's work with `ankor check` and turn the result into a branch or a pull request for a person to review.

> **The LLM proposes, the harness verifies, a human approves.**

Developed for the Software Engineering Practices course (Práticas de Engenharia de Software) at the Faculty of Sciences, University of Lisbon (2026/2027).

> **Status:** the latest release is 0.3.0, on [PyPI](https://pypi.org/project/ankor/) and [GitHub](https://github.com/andreesilvaa2007-max/ankor/releases) ([changelog](https://github.com/andreesilvaa2007-max/ankor/blob/main/CHANGELOG.md)). Implemented: `ankor new` (Java and Python packs, with `--github` and `--describe`), `ankor check`, `ankor run`, `ankor shell`, `ankor doctor`, `ankor agent login`/`status` and `ankor task`. Decisions are recorded in [`docs/explanation/adr/`](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/explanation/adr/README.md); what is still planned is in the [roadmap](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/roadmap.md).

## Table of contents

- [Background](#background)
- [Install](#install)
- [Usage](#usage)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [License](#license)

## Background

The name comes from *anchor*, which keeps a ship from drifting with the current. Ankor keeps a project from drifting in quality, versions and conventions while an AI agent makes fast changes, and `ankor check` is the fixed reference every change is measured against.

A *harness* is the scaffolding around a project: everything that is not business logic but makes sure the code is built, tested and verified the same way every time. Ankor runs every command inside the project's container, so the result does not depend on what is installed on the computer.

Ankor has two language packs, Java and Python (`ankor new <name> --lang python`). A generated Java project includes:

- a container environment (`Dockerfile`, `compose.yaml`, devcontainer);
- Maven with the Maven Wrapper, JUnit 5, AssertJ and JaCoCo coverage thresholds;
- static analysis profiles: Spotless, Error Prone with NullAway, Checkstyle, SpotBugs, Checker Framework and LiquidJava;
- Git hooks with pre-commit (formatting, secrets, Conventional Commits, `ankor check` before each push);
- GitHub Actions for CI and releases, and Dependabot;
- `AGENTS.md`, `CLAUDE.md`, Claude Code commands and decision records (`docs/adr/`).

## Install

Requirements: Git, Docker with the Compose plugin (on Ubuntu, `sudo apt install docker.io docker-compose-v2`) and [uv](https://docs.astral.sh/uv/). `ankor doctor` checks them.

```sh
uv tool install ankor        # from PyPI
ankor --version
uv tool upgrade ankor        # later, to update
```

Other ways to install:

```sh
uv tool install ankor==0.3.0                                               # a specific version
uv tool install git+https://github.com/andreesilvaa2007-max/ankor@v0.3.0   # a tag, straight from GitHub
uv tool install ./ankor-0.3.0-py3-none-any.whl                            # the wheel of a GitHub release
uv tool install .                                                         # a checkout, for example the submitted archive
```

Each [GitHub release](https://github.com/andreesilvaa2007-max/ankor/releases) has the wheel, the source archive and `SHA256SUMS`; check a download with `sha256sum -c SHA256SUMS`.

## Usage

```sh
ankor new notas --lang java          # create a Java project and check it (a few minutes the first time)
cd notas
ankor check                          # verify formatting, analysis, build, tests and coverage
ankor run -- 12 15 18                # build and run the program in its container
ankor doctor                         # diagnose Docker, Git, the project and the agent

ankor agent login                    # once per project: log the agent in inside the container
ankor task "add a command that prints the average of the numbers given"
```

Start with the [tutorial](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/tutorial/README.md). All commands and options: [`docs/reference/commands.md`](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/reference/commands.md).

## Documentation

The documentation is published at **https://andreesilvaa2007-max.github.io/ankor/**, built from the Markdown in `docs/`.

The documentation follows [Diátaxis](https://diataxis.fr/); the index is [`docs/README.md`](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/README.md).

- Tutorial: [your first project](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/tutorial/README.md)
- How-to guides: [list](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/how-to/README.md)
- Reference: [commands](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/reference/commands.md), [`.ankor.yaml`](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/reference/ankor-yaml.md), [generated files](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/reference/generated-project.md)
- Explanation: [architecture](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/explanation/architecture.md), [requirements](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/explanation/requirements.md), [limitations](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/explanation/limitations.md), [decisions (ADRs)](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/explanation/adr/README.md)

## Contributing

See [`CONTRIBUTING.md`](https://github.com/andreesilvaa2007-max/ankor/blob/main/CONTRIBUTING.md) for the development environment, workflow and conventions. In short:

- GitHub Flow: short-lived branches (`feat/`, `fix/`, `docs/`, `ci/`…) from `main`; code enters through pull requests with green CI and review.
- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/).
- A new or revised technical decision gets a new ADR in [`docs/explanation/adr/`](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/explanation/adr/README.md), using the [MADR template](https://github.com/andreesilvaa2007-max/ankor/blob/main/docs/explanation/adr/template.md).

## License

[Apache License 2.0](https://github.com/andreesilvaa2007-max/ankor/blob/main/LICENSE) © 2026 André Gonçalves and João Pires. Anyone redistributing this software, modified or not, must retain the [`NOTICE`](https://github.com/andreesilvaa2007-max/ankor/blob/main/NOTICE) file.
