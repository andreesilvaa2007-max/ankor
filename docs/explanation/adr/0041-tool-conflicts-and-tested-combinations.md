---
status: accepted
date: 2026-11-24
---

# ADR-0041: Tool conflicts and tested combinations

## Context and problem statement

Spotless and Checkstyle can contradict each other; NullAway and the Checker Framework overlap on null checking.

## Decision drivers

* non-overlapping responsibilities
* team-specific conventions
* fast pull requests

## Considered options

* Checkstyle with `google_checks`
* Checkstyle without formatting rules, rules owned by the project
* Checker Framework replaces NullAway in `strict`
* Checker Framework without its nullness checker
* End-to-end: `recommended` on pull requests, all profiles weekly

## Decision outcome

Chosen options: "Checkstyle without formatting rules, rules owned by the project", "Checker Framework without its nullness checker", "End-to-end: `recommended` on pull requests, all profiles weekly", because each tool has one responsibility and coding conventions belong to the team.

Formatting belongs to Spotless only, applying google-java-format in Google Java Style (2-space indentation, 100 columns). Checkstyle checks conventions (names, imports, Javadoc, common mistakes); `config/checkstyle.xml` is Checkstyle's official `google_checks.xml` with every formatting rule removed, for the team to adapt. In `strict`, the Checker Framework runs the Index and Regex checkers but not nullness. The end-to-end test runs `recommended` on every pull request and all three profiles weekly; free combinations are not tested.

### Consequences

* Bad, because free combinations are untested

### Confirmation

The weekly workflow tests all three profiles.

## Pros and cons of the options

### Checkstyle with `google_checks`

* Good, because aligned with google-java-format
* Bad, because duplicated checks

### Checkstyle without formatting rules, rules owned by the project (chosen)

* Good, because clean split; conventions defined by the team
* Bad, because starter file must avoid formatting rules

### Checker Framework replaces NullAway in `strict`

* Good, because a single null checker
* Bad, because the profile is no longer cumulative

### Checker Framework without its nullness checker (chosen)

* Good, because no overlap; cumulative profile
* Bad, because configuration to explain

### End-to-end: `recommended` on pull requests, all profiles weekly (chosen)

* Good, because fast pull requests; every profile verified
* Bad, because a broken profile may go unnoticed for a week

## More information

* Decision 34c in the decision plan ([roadmap](../../roadmap.md)).
