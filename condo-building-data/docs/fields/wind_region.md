# Wind region

Field: `wind_region` | Group: location | Type/units: string

## Definition

Single display classification for the selected code context.

Allowed values: HVHZ, WBDR, None, Unknown.

## Source and locator

- `CODE_TEXT`: Applicable Florida code and local amendments. Status: `to_select`.
- `COUNTY_GIS`: County parcel and building GIS sources. Status: `to_select`.
- `ASCE_TOOL`: [ASCE Hazard Tool documentation](https://www.asce.org/publications-and-news/asce-hazard-tool/about/). Status: `reference_reviewed`.

Exact mapping or required evidence: Jurisdiction, WBDR definition, wind report and applicable edition.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Evaluate HVHZ first, then WBDR outside HVHZ, then None only if both exclusions are established. Unknown remains distinct. Record code context and conditional criteria.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G3. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

A confirmed HVHZ location displays HVHZ, without a second competing WBDR display field.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.
