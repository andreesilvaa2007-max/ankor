# `.github/pull_request_template.md`, `.github/ISSUE_TEMPLATE/`

> **Status:** implemented. The example is shortened; the files in `src/ankor/packs/java/template/` are the full version.

## What it is

Pull request template and issue forms.

## Purpose

Consistent pull requests and issues; bug reports include what is needed to reproduce them. `.github/pull_request_template.md` (what changes, why, how it was verified) and two issue forms in `.github/ISSUE_TEMPLATE/`: `bug_report.yml` (steps, expected and actual behaviour, version, operating system, `ankor doctor` output) and `feature_request.yml` (problem, proposed solution, alternatives).

## Example

```markdown
## What changes
## Why
<!-- related issue or ADR -->
## How it was verified
- [ ] `ankor check` passes
- [ ] tests added or updated
- [ ] documentation or ADR updated
```

## Ownership

- **Edited after generation by:** The team.
- **May the `ankor task` agent change it?** No.

## See also

- [ADR-0027](../../explanation/adr/0027-pull-request-and-issue-templates.md)
- [Issue and pull request templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests) (official documentation)
- [Overview of generated files](../generated-project.md)
