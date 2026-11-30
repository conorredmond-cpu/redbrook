# Risk category

Field: `risk_category` | Group: wind | Type/units: string|null

## Definition

Risk category used for the relevant wind calculation.

Allowed values: I, II, III, IV, null.

## Source and locator

- `CODE_TEXT`: Applicable Florida code and local amendments. Status: `to_select`.
- `PERMIT_RECORD`: Jurisdiction permit and approved-plan records. Status: `to_select`.
- `ASCE_TOOL`: [ASCE Hazard Tool documentation](https://www.asce.org/publications-and-news/asce-hazard-tool/about/). Status: `reference_reviewed`.

Exact mapping or required evidence: Occupancy and risk-category provisions; report input.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Establish applicable category or label a code-based assumption. Do not silently default every condominium to II; preserve the input and rationale.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G3. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

Category II may be a supported assumption, not a verified design fact.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.
