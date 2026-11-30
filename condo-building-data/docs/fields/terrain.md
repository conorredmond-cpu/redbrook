# Code wind exposure

Field: `terrain` | Group: location | Type/units: string|null

## Definition

Exposure category under the applicable wind-standard method.

Allowed values: B, C, D, null.

## Source and locator

- `CODE_TEXT`: Applicable Florida code and local amendments. Status: `to_select`.
- `LAND_COVER`: Exposure classification evidence. Status: `to_select`.
- `ICC_EXPOSURE`: [ICC ASCE 7-22 wind-load training reference](https://www.iccsafe.org/wp-content/uploads/DemystifyingLoads_24IBC_ASCE7-22_EC-85122-Part2.pdf). Status: `reference_reviewed`.

Exact mapping or required evidence: Versioned directional exposure rules and dated surroundings.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Use B/C/D under the reviewed standard; record direction, fetch, height and changes in surroundings. This replaces the provisional A/B/C shorthand. Do not equate a land-cover pixel with exposure.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G3. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

Boundary or mixed directional exposures require review.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.
