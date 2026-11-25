# `LICENSE`

> **Status:** implemented.

## What it is

Licence text of the project, written by `ankor new --license mit|apache-2.0|gpl-3.0`. With `--license none` (the default) no `LICENSE` file is created.

The texts come from `src/ankor/licenses/` in Ankor (taken from choosealicense.com), not from the language pack. In the MIT text the year is the creation year and the copyright holder is Git's `user.name`, or "The <name> authors" when it is not set. The licence is also named in `pom.xml` (`<licenses>`) and in the README.

## Purpose

States what others may do with the code.

## Example

```text
MIT License

Copyright (c) 2026 André Gonçalves
…
```

## Ownership

- **Edited after generation by:** The team.
- **May the `ankor task` agent change it?** Yes.

## See also

- [ADR-0028](../../explanation/adr/0028-licence-and-visibility.md)
- [choosealicense.com](https://choosealicense.com/) (official documentation)
- [Overview of generated files](../generated-project.md)
