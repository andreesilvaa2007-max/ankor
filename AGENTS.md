# Instructions for AI coding agents

These instructions apply to any AI agent working on this repository (the harness itself). Until the harness can generate this file for its own repository ([ADR-0075](docs/explanation/adr/0075-dogfooding-the-harness-manages-its-own-repository.md)), it is maintained by hand.

## Before you start

1. Read [`CONTRIBUTING.md`](CONTRIBUTING.md): workflow, commit messages, code conventions and testing rules.
2. Read [`docs/explanation/architecture.md`](docs/explanation/architecture.md) and any ADR related to the code you are changing ([index](docs/explanation/adr/README.md)).
3. If a change contradicts an accepted ADR, stop and say so instead of changing the behaviour silently.

## Rules

- Work on a branch and open a pull request; never commit code directly to `main`.
- Keep the layering: `cli` → `commands` → `services`. Only `services` may call external tools.
- Type-annotate all code; keep `ruff` and `mypy` clean.
- Add tests for new code. Never delete, weaken or skip a test to make it pass.
- Never call a real AI agent from automated tests.
- Load YAML only with `yaml.safe_load`. Justify every `subprocess` call flagged by ruff in a comment.
- Do not modify CI workflows, `CONTRIBUTING.md`, this file or `CLAUDE.md` unless the task explicitly asks for it.
- Write code, messages and documentation in English.

## Definition of done

- `uv run ruff format --check .`, `uv run ruff check .`, `uv run mypy` and `uv run pytest` pass.
- Documentation and reference pages are updated when behaviour or generated files change.
- The pull request description explains what changed, why, and how it was verified.
