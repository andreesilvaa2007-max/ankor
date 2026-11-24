# `config/checkstyle.xml`

> **Status:** specification. The example is illustrative.

## What it is

Checkstyle coding-convention rules.

## Purpose

Holds the team's conventions (names, imports, method length); formatting belongs to Spotless.

## Example

```xml
<!-- Minimal starting point: adapt to the team's conventions. No formatting rules. -->
<module name="Checker">
  <module name="TreeWalker">
    <module name="TypeName"/>
    <module name="MethodName"/>
    <module name="UnusedImports"/>
    <module name="MethodLength"><property name="max" value="60"/></module>
  </module>
</module>
```

## Ownership

- **Edited after generation by:** The team.
- **May the `harness task` agent change it?** Yes.

## See also

- [ADR-0041](../../explanation/adr/0041-tool-conflicts-and-tested-combinations.md)
- [Checkstyle configuration](https://checkstyle.org/config.html) (official documentation)
- [Overview of generated files](../generated-project.md)
