---
status: accepted
date: 2026-11-30
---

# ADR-0082: Content of the Python pack

## Context and problem statement

[ADR-0069](0069-minimal-content-of-the-python-pack.md) chose a minimal Python pack: ruff, pytest and coverage, the container environment, and no analysis profiles, CI or release workflow. While building it, two things changed. First, the Java pack's CI, release, Dependabot and Git hook files turned out to need only a few lines changed for Python (the cache folder, the build command, the file type of the fast hook), so leaving them out saved little. Second, `ankor new --analysis-profile` would mean nothing for Python without profiles. How much should the Python pack contain?

## Decision drivers

* show that the pack contract is independent of the language, including analysis profiles
* give Python projects the same flow as Java ones (hooks, CI, release)
* keep the pack small enough to maintain and to test end to end

## Considered options

* Minimal pack, as in ADR-0069
* Minimal pack plus analysis profiles
* Profiles plus the CI, release, Dependabot and hook files of the Java pack

## Decision outcome

Chosen option: "Profiles plus the CI, release, Dependabot and hook files of the Java pack", because it reuses files that already exist with small changes and makes the Python pack a real second example of the contract.

The pack:

* starts from what `uv init --package` generates (`pyproject.toml`, `.python-version`, `src/<module>/__init__.py`), as the Java pack starts from the Maven archetype; Ankor adds a test, the development tools and their settings;
* runs `uv lock` on the computer before the first commit (the new `prepare` field of a pack), so the first commit records exact versions and every step runs with `uv run --frozen`;
* uses the official `python:3.12-slim` image with uv copied from its official image; the virtual environment and the uv cache live in Docker volumes, outside the project folder;
* offers three profiles: `basic` (ruff format and lint), `recommended` (adds mypy in strict mode, the default) and `strict` (adds bandit);
* checks coverage with `coverage report --fail-under`; coverage.py counts lines and branches together, so only `coverage.lines` applies;
* has the same CI, release (wheel, source archive and `SHA256SUMS`), Dependabot (`uv` ecosystem) and Git hook files as the Java pack.

### Consequences

* Good, because both packs offer the same commands, profiles and GitHub automation
* Good, because Ankor recognises the file and line of ruff, mypy, bandit and pytest errors
* Bad, because the Python pack has more files to keep in step with the Java pack
* Bad, because `coverage.branches` has no effect in Python projects

### Confirmation

`tests/e2e/test_python_project.py` generates a project per profile, runs `ankor check`, and checks that each tool fails its step on a file with a deliberate mistake.

## Pros and cons of the options

### Minimal pack, as in ADR-0069

* Good, because least to maintain
* Bad, because `--analysis-profile` has no meaning for Python, and generated projects have no CI

### Minimal pack plus analysis profiles

* Good, because profiles work for both languages
* Bad, because Python projects still have no hooks, CI or release

### Profiles plus the CI, release, Dependabot and hook files of the Java pack (chosen)

* Good, because parity with Java for a few lines of change per file
* Bad, because two sets of similar files to keep in step

## More information

* Supersedes [ADR-0069](0069-minimal-content-of-the-python-pack.md).
* Decision 67 in the decision plan ([roadmap](../../roadmap.md)).
