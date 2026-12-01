# Opening protection required (applicable era)

Field: `opening_protection_required_permit_era` | Group: code | Type/units: string

## Definition

Requirement under the code actually applicable to that building/scope.

Allowed values: Required, Not required, Conditional, Unknown.

## Source and locator

- `PERMIT_RECORD`: Jurisdiction permit and approved-plan records. Status: `to_select`.
- `CODE_TEXT`: Applicable Florida code and local amendments. Status: `to_select`.

Exact mapping or required evidence: Permit-era sections and supported later alterations.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Evaluate separately from 2023 reference; unknown code/permit applicability stays Unknown.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G4. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

Reference requirement Required can coexist with unknown permit-era requirement.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.
