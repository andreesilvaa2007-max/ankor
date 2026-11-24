# `.harness.yaml`

> **Status:** specification. The example is illustrative.

## What it is

Project configuration file written by the harness.

## Purpose

Records how the project was created (harness version, pack, choices) and configures `check`, `task` and `doctor`.

## Example

```yaml
# yaml-language-server: $schema=https://…/harness-yaml.schema.json
harness_version: 0.3.0
pack: java
analysis:
  profile: recommended
coverage:
  lines: 80
  branches: 70
```

## Ownership

- **Edited after generation by:** The team (editable fields are listed in the format reference).
- **May the `harness task` agent change it?** No.

## Notes

Full field reference: [`../harness-yaml.md`](../harness-yaml.md).

## See also

- [ADR-0014](../../explanation/adr/0014-interaction-model-of-harness-new.md)
- [Overview of generated files](../generated-project.md)
