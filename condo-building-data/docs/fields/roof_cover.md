# Roof cover

Field: `roof_cover` | Group: mitigation | Type/units: string|null

## Definition

Roof-cover material/system, age, installation/replacement scope and applicable code classification.

## Source and locator

- `PERMIT_RECORD`: Jurisdiction permit and approved-plan records. Status: `to_select`.
- `COUNTY_PROPERTY`: County property-appraiser building records. Status: `to_select`.
- `CODE_TEXT`: Applicable Florida code and local amendments. Status: `to_select`.

Exact mapping or required evidence: Building-specific evidence and approved component rule.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Keep observed and base contexts separate. Use verified evidence where available; derive a minimum only from applicable approved rules. Unsupported categories remain unknown; no universal post-2002 default.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G4. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

A roof permit can establish an approved system; installation evidence is still separately evaluated.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.
