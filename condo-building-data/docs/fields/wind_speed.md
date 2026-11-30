# Location-required wind speed (2023)

Field: `wind_speed` | Group: wind | Type/units: number|null; mph

## Definition

Site wind speed under the 2023 reference, with applicable Florida/local requirements.

## Source and locator

- `ASCE_TOOL`: [ASCE Hazard Tool documentation](https://www.asce.org/publications-and-news/asce-hazard-tool/about/). Status: `reference_reviewed`.
- `CODE_TEXT`: Applicable Florida code and local amendments. Status: `to_select`.

Exact mapping or required evidence: Saved report plus relevant FBC/local provisions.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Query approved coordinates, standard and risk category; reconcile local/HVHZ requirements. Never present this as the documented design speed of an existing building.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G3. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

A 2023 location speed and a permit design speed may differ; keep both.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.
