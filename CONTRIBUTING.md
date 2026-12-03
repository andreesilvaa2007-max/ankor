# Contributing

This document defines how we work on the harness. Every rule here is backed by an architecture decision record in [`docs/explanation/adr/`](docs/explanation/adr/README.md).

## Development environment

Requirements: Git, [uv](https://docs.astral.sh/uv/) and Docker.

```sh
git clone <repository-url>
cd ankor
uv sync                  # creates .venv with the exact versions from uv.lock
uv run pre-commit install   # installs the Git hooks (see below)
```

- The Python version used for development and CI is pinned in `.python-version`; uv installs it automatically ([ADR-0007](docs/explanation/adr/0007-python-version.md)).
- Dependencies are declared with minimum versions in `pyproject.toml`; exact versions live in `uv.lock`, which is committed ([ADR-0006](docs/explanation/adr/0006-installation-and-dependency-management.md), [ADR-0011](docs/explanation/adr/0011-dependency-version-constraints-for-users.md)).
- Add a dependency with `uv add <package>` (or `uv add --dev <package>` for development tools); never edit `uv.lock` by hand.
- The documentation site is built with [Zensical](https://zensical.org/) from `docs/` ([ADR-0083](docs/explanation/adr/0083-documentation-site-built-with-zensical.md)): `uv run --group docs zensical serve` previews it at http://localhost:8000, and `uv run --group docs zensical build --strict` fails on a link to a missing page or anchor, as CI does.
- `uv.lock` also lists indirect dependencies (dependencies of dependencies). Use `uv tree` to see the whole dependency tree, and `uv tree --invert --package <name>` to find out why a package is present.

## Repository layout

```
src/ankor/
├── cli.py          # command-line entry point (Click); parses arguments only
├── commands/       # one module per command; uses services
├── services/       # the only code that talks to external tools (git, Docker, agents…)
├── models/         # Pydantic models for pack.yaml, .ankor.yaml and agent adapters
├── packs/          # one folder per language: pack.yaml + template/ (no Python code)
└── agents/         # one YAML adapter per agent
tests/
├── unit/           # fast tests; external tools replaced by mocks
├── integration/    # real git in temporary folders, no Docker
└── e2e/            # generate a project per pack and run ankor check (CI)
docs/               # Diátaxis: tutorial/, how-to/, reference/, explanation/
```

Layering rule: `cli` → `commands` → `services`. Commands never call external tools directly; services never contain command logic ([ADR-0008](docs/explanation/adr/0008-code-organisation.md)).

## Workflow

We follow **GitHub Flow** ([ADR-0021](docs/explanation/adr/0021-branching-model.md)):

1. Create a short-lived branch from `main`, named after the type of change: `feat/…`, `fix/…`, `docs/…`, `test/…`, `ci/…`, `refactor/…`, `chore/…`. Branches created by `ankor task` use `agent/…`.
2. Commit small, self-contained changes (see [commit messages](#commit-messages)).
3. Open a pull request using the template and keep it focused on one feature or fix.
4. Merge only when CI is green and the other team member has reviewed and understood the change.
5. Pull requests are merged with a **merge commit**, so that individual commits are preserved and each feature is visible in the history ([ADR-0076](docs/explanation/adr/0076-pull-request-merge-method.md)).

Documentation-only changes may be pushed directly to `main`. Code always goes through a pull request.

## Commit messages

Commits follow [Conventional Commits](https://www.conventionalcommits.org/) ([ADR-0024](docs/explanation/adr/0024-commit-messages.md)):

```
<type>(<optional scope>): <summary in the imperative, lower case, no final period>

<optional body explaining what and why>
```

| Type | Use for |
|---|---|
| `feat` | a new feature |
| `fix` | a bug fix |
| `docs` | documentation only |
| `test` | adding or changing tests |
| `refactor` | code change that neither fixes a bug nor adds a feature |
| `build` | build system or dependencies |
| `ci` | CI configuration |
| `chore` | maintenance that does not fit the above |

Examples: `feat(new): render *.j2 templates with Jinja2`, `fix(check): skip steps whose dependencies failed`, `docs(adr): add ADR-0077 (…)`.

A breaking change is marked with `!` after the type (`feat!: …`) or a `BREAKING CHANGE:` footer. Commits created by `ankor task` carry the trailers `Ankor-Task:` and `Agent:`.

Each commit should do one thing. Unrelated changes go into separate commits, even in the same pull request.

## Code conventions

- Every module, class and function has a docstring explaining what it does, and comments explain how each non-obvious step works and why. Code is written to be understood by every team member, not only by its author.
- Python 3.12+, fully type-annotated; checked with **mypy** and the Pydantic plugin ([ADR-0042](docs/explanation/adr/0042-python-quality-tools-for-the-harness.md)).
- Formatting and linting with **ruff**, including the security rules (`S`). Any justified exception (for example a reviewed `subprocess` call) must carry an inline comment explaining why.
- Comments in pack templates are read by the users of generated projects: they explain the reason for each setting in plain words and may link to Ankor's reference pages, but never cite ADR numbers (a test enforces this). Ankor's own code and `pack.yaml` may cite ADRs.
- YAML is always loaded with `yaml.safe_load` ([ADR-0009](docs/explanation/adr/0009-pack-configuration-format.md)).
- Code, identifiers, CLI messages and option values are in English ([ADR-0067](docs/explanation/adr/0067-language-of-cli-messages-values-and-source-code.md)).
- Every command supports `--json`; human output uses Rich, with ✓/✗ status symbols and no decorative emoji ([ADR-0015](docs/explanation/adr/0015-prompts-and-terminal-output.md), [ADR-0023](docs/explanation/adr/0023-how-agents-discover-and-use-the-harness.md)).

## Git hooks

[`.pre-commit-config.yaml`](.pre-commit-config.yaml) runs the checks on every commit and push, whoever makes them and with whatever tool ([ADR-0079](docs/explanation/adr/0079-git-hooks-for-the-harness-repository.md)):

- before each commit: `ruff format`, `ruff check --fix` and `mypy`;
- after the message is written: the message must follow Conventional Commits (`scripts/check_commit_message.py`);
- before each push: the whole `pytest` suite.

Install them once per clone with `uv run pre-commit install`, and run them on every file with `uv run pre-commit run --all-files`. If ruff reformats a file, the commit stops: add the changed files and commit again.

## Claude Code hooks

When an AI agent (Claude Code) works on this repository, the hooks in [`.claude/`](.claude/settings.json) apply the same rules automatically — the mechanism Ankor itself uses for generated projects ([ADR-0058](docs/explanation/adr/0058-claude-code-hooks.md)):

- after every edit of a Python file: `ruff format` and `ruff check --fix`, with remaining problems reported to the agent;
- before every `git commit -m`: the message must follow Conventional Commits;
- before the agent finishes: ruff, mypy and pytest must pass.

## Testing

- New code requires new tests ([ADR-0034](docs/explanation/adr/0034-who-writes-the-tests.md)). Never weaken or delete a test to make it pass; if a test is wrong, explain why in the pull request.
- Unit tests mock `services`; integration tests use real git in `tmp_path`; end-to-end tests generate real projects and run them with Docker ([ADR-0038](docs/explanation/adr/0038-testing-the-harness-itself.md)). They are skipped unless `ANKOR_E2E=1`: run them with `ANKOR_E2E=1 uv run pytest -m e2e` (a few minutes; `ANKOR_E2E_PROFILES=basic,strict` chooses the profiles). CI runs `recommended` on every pull request and all profiles every week (`weekly.yml`).
- Automated tests never call a real AI agent; the agent is always simulated.

## Architecture decisions

Significant technical decisions are recorded as ADRs in [`docs/explanation/adr/`](docs/explanation/adr/README.md), using the [MADR template](docs/explanation/adr/template.md):

1. Copy `template.md` to `NNNN-short-title.md` using the next number.
2. Fill in the context, drivers, options with their pros and cons, outcome and confirmation.
3. Add the ADR to the index.
4. Until the first release (v0.1.0), an ADR may be rewritten when the team changes the decision; the previous version stays in the Git history. From v0.1.0 on, ADRs are never deleted or rewritten: to change a decision, write a new ADR that supersedes the old one and update the old one's status.

## Documentation

Documentation is written in English and organised with [Diátaxis](https://diataxis.fr/) ([ADR-0064](docs/explanation/adr/0064-general-documentation-and-architecture.md)). Every file generated by the harness has a reference page in [`docs/reference/files/`](docs/reference/files/README.md) ([ADR-0061](docs/explanation/adr/0061-documentation-of-generated-files.md)).

## Dependency updates

Dependabot proposes updates weekly. When an update breaks the build: split grouped updates to find the culprit, try `ankor task --branch <dependabot-branch>`, otherwise fix it by hand in the pull request, and as a last resort ignore the version and open an issue ([ADR-0032](docs/explanation/adr/0032-policy-when-an-update-breaks-the-build.md)).

## Releasing

Versions follow SemVer and come from Git tags (`vX.Y.Z`); the package version is derived from the tag ([ADR-0025](docs/explanation/adr/0025-versioning.md), [ADR-0049](docs/explanation/adr/0049-releasing-and-distributing-the-harness.md)).

1. On a branch, regenerate the changelog with git-cliff (configuration in `cliff.toml`):
   `git-cliff --tag vX.Y.Z -o CHANGELOG.md` (for example through `docker run --rm --user "$(id -u):$(id -g)" -e GITHUB_REPOSITORY=andreesilvaa2007-max/ankor -v "$PWD":/app -w /app ghcr.io/orhun/git-cliff/git-cliff:latest --tag vX.Y.Z -o CHANGELOG.md`). `GITHUB_REPOSITORY` makes the commit hashes links to GitHub, as in CI; `--user` keeps the file yours.
2. Open a pull request `chore(release): vX.Y.Z` with the new `CHANGELOG.md` and merge it.
3. Tag the merge commit on `main` and push the tag: `git tag vX.Y.Z && git push origin vX.Y.Z`.
4. `release.yml` builds the wheel and sdist with `uv build`, writes `SHA256SUMS`, generates the release notes and publishes the GitHub release "Ankor X.Y.Z". Its `pypi` job then uploads the same wheel and sdist to [PyPI](https://pypi.org/project/ankor/) with trusted publishing ([ADR-0084](docs/explanation/adr/0084-publishing-the-harness-on-pypi.md)).

A version on PyPI can never be replaced, only yanked: check the changelog and the README (PyPI's project page) before tagging.

Trusted publishing is set up once, by a maintainer, on pypi.org: *Your account → Publishing → Add a new pending publisher → GitHub*, with project name `ankor`, owner `andreesilvaa2007-max`, repository `ankor`, workflow `release.yml` and environment `pypi`. No token is stored in GitHub.

