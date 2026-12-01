# Reference wind-speed basis

Field: `wind_speed_basis` | Group: wind | Type/units: string

## Definition

Measurement and design basis accompanying the speed.

## Source and locator

- `ASCE_TOOL`: [ASCE Hazard Tool documentation](https://www.asce.org/publications-and-news/asce-hazard-tool/about/). Status: `reference_reviewed`.
- `CODE_TEXT`: Applicable Florida code and local amendments. Status: `to_select`.

Exact mapping or required evidence: Report metadata and code definitions.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Retain mph, ultimate/nominal basis, gust averaging and reference conditions. Any conversion must be explicit and versioned.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G3. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

2023 reference: ultimate 3-second gust; confirm report conditions.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.
