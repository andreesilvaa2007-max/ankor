# `.github/dependabot.yml`

> **Status:** implemented. The example is shortened; the files in `src/ankor/packs/java/template/` are the full version.

## What it is

Dependabot configuration.

## Purpose

Proposes updates for Maven dependencies, GitHub Actions and the Docker base image, weekly. Minor and patch updates are grouped into one pull request per ecosystem (Maven, Actions); major updates come one by one.

## Example

```yaml
version: 2
updates:
  - package-ecosystem: maven
    directory: /
    schedule: {interval: weekly}
    groups:
      minor-and-patch: {update-types: [minor, patch]}
  - package-ecosystem: github-actions
    directory: /
    schedule: {interval: weekly}
  - package-ecosystem: docker
    directory: /
    schedule: {interval: weekly}
```

## Ownership

- **Edited after generation by:** The team.
- **May the `ankor task` agent change it?** No.

## See also

- [ADR-0031](../../explanation/adr/0031-dependency-updates.md)
- [Dependabot](https://docs.github.com/en/code-security/dependabot) (official documentation)
- [Overview of generated files](../generated-project.md)
