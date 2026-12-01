# AIR construction code

Field: `air_construction_code` | Group: building | Type/units: string|null

## Definition

Supported model construction classification, when mapping is established.

## Source and locator

- `AIR_MAPPING`: AIR construction-code definitions. Status: `to_select`.

Exact mapping or required evidence: Construction narrative + exact AIR model mapping/version.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Require a documented construction description supporting the assigned code. Leave unknown when only an incompatible source class is available.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G4. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

Unsupported mapping from CONST_CLASS=3 remains unknown.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.
