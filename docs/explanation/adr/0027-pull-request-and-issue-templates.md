---
status: proposed
date: 2026-11-24
---

# ADR-0027: Pull request and issue templates

## Context and problem statement

Without structure, pull requests and issues are described inconsistently; pull requests opened for agents must be easy to review.

## Decision drivers

* consistency
* effective human review
* reproducible bug reports

## Considered options

* None
* Pull request template only
* Pull request template and text issue templates
* Pull request template and issue forms
* Issue forms plus agent pull requests filled in automatically

## Decision outcome

Chosen option: "Issue forms plus agent pull requests filled in automatically", because it makes human review easier and bug reports reproducible.

`.github/pull_request_template.md` (what changes, why, how it was verified, with a checklist) and YAML issue forms in `.github/ISSUE_TEMPLATE/` (bug: harness version, OS, steps, expected vs actual, `harness doctor` output; feature request). `harness task` fills in the template with the original request, changes, `check` result and number of attempts.

### Consequences

* Bad, because issues will be rarely used

### Confirmation

Pull requests from `harness task` use the template (tested with a simulated agent).

## Pros and cons of the options

### None

* Good, because no work
* Bad, because traceability suffers

### Pull request template only

* Good, because consistent pull requests
* Bad, because free-form issues

### Pull request template and text issue templates

* Good, because bugs with steps
* Bad, because rarely used by two people

### Pull request template and issue forms

* Good, because complete bug reports, including `doctor` output
* Bad, because more work

### Issue forms plus agent pull requests filled in automatically (chosen)

* Good, because consistent pull requests from people and agents
* Bad, because work in `harness task`

## More information

* Decision 25 in the decision plan ([roadmap](../../roadmap.md)).
