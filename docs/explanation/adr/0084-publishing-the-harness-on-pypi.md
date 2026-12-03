---
status: accepted
date: 2026-12-03
---

# ADR-0084: Publishing the harness on PyPI

## Context and problem statement

[ADR-0049](0049-releasing-and-distributing-the-harness.md) publishes each version as a GitHub release (wheel, source archive, `SHA256SUMS`) and left PyPI for after the assessment, because the repository was private. The repository is now public, so anyone can download the release, but installing still needs a long URL or a downloaded file. Should Ankor also be published on PyPI, and how?

## Decision drivers

* `uv tool install ankor`, the usual way to install a Python tool
* no secret to store or leak
* the files on PyPI are the same as those of the GitHub release

## Considered options

* GitHub releases only, as in ADR-0049
* PyPI with an API token stored as a repository secret
* PyPI with trusted publishing, from the release workflow

## Decision outcome

Chosen option: "PyPI with trusted publishing, from the release workflow", because it gives the usual installation command without any stored secret.

`release.yml` keeps building the files and publishing the GitHub release, now named "Ankor X.Y.Z". A second job, `pypi`, runs after it in the `pypi` environment and uploads the same wheel and source archive with `pypa/gh-action-pypi-publish`. PyPI accepts the upload because GitHub gives the job a short-lived token that proves the repository, the workflow and the environment; PyPI is configured once to trust exactly that combination. The README, which PyPI shows as the project page, links to GitHub with full URLs. The first version on PyPI is 0.2.1; 0.2.0 stays on GitHub only, because its README still described installing 0.1.0.

### Consequences

* Good, because `uv tool install ankor` and `uv tool upgrade ankor` work
* Good, because there is no token to rotate or leak
* Bad, because a version published on PyPI can never be replaced, only yanked
* Bad, because the publisher must be configured once on pypi.org by a maintainer

### Confirmation

After a tag, `https://pypi.org/project/ankor/` shows the version, and `uv tool install ankor==X.Y.Z` installs it.

## Pros and cons of the options

### GitHub releases only, as in ADR-0049

* Good, because nothing new to maintain
* Bad, because installation needs a URL or a downloaded file

### PyPI with an API token stored as a repository secret

* Good, because simple to set up
* Bad, because a long-lived secret that can leak and must be rotated

### PyPI with trusted publishing, from the release workflow (chosen)

* Good, because no secret, and the upload is tied to this workflow
* Bad, because a one-time setup on pypi.org

## More information

* Supersedes the "PyPI after the assessment" part of [ADR-0049](0049-releasing-and-distributing-the-harness.md).
* Decision 69 in the decision plan ([roadmap](../../roadmap.md)).
* [Trusted publishing](https://docs.pypi.org/trusted-publishers/) on PyPI.
