# Change the coverage thresholds or the analysis profile

## Coverage thresholds

Edit `.ankor.yaml`:

```yaml
coverage:
  lines: 85
  branches: 75
```

`ankor check` passes these values to JaCoCo (`-Dcoverage.lines=85 -Dcoverage.branches=75`), so nothing else needs to change. The defaults in `pom.xml` are only used when Maven runs without Ankor.

## Analysis profile

The tools are chosen when the project is created:

```sh
ankor new notas --analysis-profile strict          # basic, recommended (default) or strict
ankor new notas --analysis spotless,checkstyle     # individual tools
```

| Profile | Tools |
|---|---|
| `basic` | Spotless (formatting), Error Prone with NullAway (null safety) |
| `recommended` | `basic` plus Checkstyle and SpotBugs |
| `strict` | `recommended` plus the Checker Framework (index and regex checkers) and LiquidJava |

In an existing project, `analysis.tools` in `.ankor.yaml` decides which steps `ankor check` runs, but the Maven plugins come from `pom.xml`, which was generated with the original tools. To add a tool, add its plugin to `pom.xml` (the [pom.xml reference](../reference/files/pom-xml.md) lists the configuration of each one) and its name to `analysis.tools`.

Formatting problems are fixed with `./mvnw spotless:apply` (or `ankor shell`, then the same command).
