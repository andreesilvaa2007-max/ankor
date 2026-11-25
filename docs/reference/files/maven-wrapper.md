# `mvnw`, `mvnw.cmd`, `.mvn/wrapper/`

> **Status:** implemented. The example is shortened; the template in `src/ankor/packs/java/template/` is the full version.

## What it is

Maven Wrapper: a script that downloads and runs a pinned Maven version.

## Purpose

Keeps the Maven version in the project's Git history, identical everywhere.

## How it works

`mvnw` (Linux and macOS) and `mvnw.cmd` (Windows) download the Maven version named in `.mvn/wrapper/maven-wrapper.properties` the first time they run and then use it, so everyone builds with the same Maven without installing it. The files were generated with the official `maven-wrapper-plugin` 3.3.4 (`mvn wrapper:wrapper -Dmaven=3.10.2`, type `only-script`).

## Example

```properties
wrapperVersion=3.3.4
distributionType=only-script
distributionUrl=https://repo.maven.apache.org/maven2/org/apache/maven/apache-maven/3.10.2/apache-maven-3.10.2-bin.zip
```

## Ownership

- **Edited after generation by:** Nobody (updated by Dependabot or by hand).
- **May the `ankor task` agent change it?** Yes.

## See also

- [ADR-0018](../../explanation/adr/0018-base-image.md)
- [Maven Wrapper](https://maven.apache.org/tools/wrapper/) (official documentation)
- [Overview of generated files](../generated-project.md)
