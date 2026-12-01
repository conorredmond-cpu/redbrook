# Roll stage

Field: `roll_stage` | Group: identity | Type/units: string

## Definition

Certification stage of the selected source file.

Allowed values: F, P. P is supplemental only; the production input requirement remains F.

## Source and locator

- `DOR_PORTAL`: [DOR assessment-roll and GIS data portal](https://www.floridarevenue.com/property/Pages/DataPortal_RequestAssessmentRollGISData.aspx). Status: `reference_reviewed`.

Exact mapping or required evidence: File listing, certification metadata and submission identifier.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Require Final (F) for the production input manifest and retain revision evidence. Preliminary (P) may be retained only in a separate labeled supplemental manifest, excluded from Final production inputs unless scope is explicitly changed. FILE_T=R means real property, not Final; never filter FILE_T=F.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G1. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

F

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.
