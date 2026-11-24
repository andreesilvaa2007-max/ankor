---
status: accepted
date: 2026-11-24
---

# ADR-0062: ADR template

## Context and problem statement

Established formats include Nygard's (2011) and MADR, which adds decision drivers, pros and cons per option and confirmation.

## Decision drivers

* record the trade-off of each option
* recognised format
* generated projects adopt the practice

## Considered options

* Keep the previous format
* Nygard
* Full MADR
* Short MADR
* Full MADR, also in generated projects

## Decision outcome

Chosen option: "Full MADR, also in generated projects", because it records the advantages and drawbacks of each option, not only the chosen one.

All ADRs use the full MADR template with front matter (status, date, decision makers). Generated projects include `docs/adr/` with the template and a first ADR adopting ADRs.

### Consequences

* Bad, because longer ADRs

### Confirmation

Every ADR follows the template; generated projects include `docs/adr/`.

## Pros and cons of the options

### Keep the previous format

* Good, because no work
* Bad, because no pros and cons per option

### Nygard

* Good, because original and short
* Bad, because no options

### Full MADR

* Good, because records trade-offs
* Bad, because longer ADRs

### Short MADR

* Good, because shorter
* Bad, because less detail

### Full MADR, also in generated projects (chosen)

* Good, because projects start with the practice
* Bad, because existing ADRs must be converted

## More information

* Decision 60b in the decision plan ([roadmap](../../roadmap.md)).
