# Roof shape

Field: `roof_shape` | Group: mitigation | Type/units: string|null

## Definition

Shape of the resolved building roof, with any required geometric proportions.

## Source and locator

- `PERMIT_RECORD`: Jurisdiction permit and approved-plan records. Status: `to_select`.
- `COUNTY_PROPERTY`: County property-appraiser building records. Status: `to_select`.
- `CODE_TEXT`: Applicable Florida code and local amendments. Status: `to_select`.

Exact mapping or required evidence: Building-specific evidence and approved component rule.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Keep whole-roof observations, research candidates and code-floor assumptions separate. Use matched imagery/plans/inspections with mixed-roof proportions where required. A shape label does not establish pitch or carrier credit. Unsupported categories remain unknown; no universal post-2002 default.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G4. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

A mixed hip/gable roof requires proportions before a carrier shape category is assigned.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.

## 2026-11-30 scope extension

See [imagery, MF and unit evidence rules](../imagery-unit-enrichment.md). Additional source routes: BUILDING_IMAGERY, UNIT_LISTING. Methods remain specified, not production-approved.
