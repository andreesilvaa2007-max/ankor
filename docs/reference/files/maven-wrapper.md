# `mvnw`, `mvnw.cmd`, `.mvn/wrapper/`

> **Status:** specification. The example is illustrative.

## What it is

Maven Wrapper: a script that downloads and runs a pinned Maven version.

## Purpose

Keeps the Maven version in the project's Git history, identical everywhere.

## Example

```properties
# .mvn/wrapper/maven-wrapper.properties
distributionUrl=https://repo.maven.apache.org/maven2/org/apache/maven/apache-maven/3.9.9/apache-maven-3.9.9-bin.zip
```

## Ownership

- **Edited after generation by:** Nobody (updated by Dependabot or by hand).
- **May the `harness task` agent change it?** Yes.

## See also

- [ADR-0018](../../explanation/adr/0018-base-image.md)
- [Maven Wrapper](https://maven.apache.org/tools/wrapper/) (official documentation)
- [Overview of generated files](../generated-project.md)
