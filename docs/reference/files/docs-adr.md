# `docs/adr/`

> **Status:** implemented. The example is shortened; the files in `src/ankor/packs/java/template/` are the full version.

## What it is

Decision records of the generated project, with the MADR template and a first ADR.

## Purpose

The project records its own technical decisions from the start.

Both files come from the official MADR repository at tag 4.0.0 (MIT or CC0): `template/adr-template.md` becomes `template.md`, and MADR's own first decision, "Use Markdown Architectural Decision Records", becomes `0001-use-markdown-architectural-decision-records.md`, with front matter giving the status and the project's creation date.

## Example

```text
docs/adr/
├── template.md
└── 0001-use-markdown-architectural-decision-records.md
```

## Ownership

- **Edited after generation by:** The team.
- **May the `ankor task` agent change it?** Yes.

## See also

- [ADR-0062](../../explanation/adr/0062-adr-template.md)
- [MADR](https://adr.github.io/madr/) (official documentation)
- [Overview of generated files](../generated-project.md)
