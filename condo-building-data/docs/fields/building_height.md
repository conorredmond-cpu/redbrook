# Building height

Field: `building_height` | Group: building | Type/units: number|null; feet

## Definition

Height under the definition required by the selected code rule.

## Source and locator

- `PERMIT_RECORD`: Jurisdiction permit and approved-plan records. Status: `to_select`.
- `COUNTY_PROPERTY`: County property-appraiser building records. Status: `to_select`.

Exact mapping or required evidence: Approved elevations and exact height definition.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Retain measurement basis such as mean roof height; do not convert a story count to feet without a separately labeled supported assumption.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G3. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

A rule requiring mean roof height cannot use an unspecified maximum height without review.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.
