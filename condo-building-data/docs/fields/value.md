# Value

Field: `value` | Group: audit | Type/units: metadata

## Definition

Typed content conforming to the referenced dictionary field.

## Source and locator

- `PROJECT_METHOD`: Redbrook project decisions and derivation methods. Status: `project_method`.

Exact mapping or required evidence: Acquisition, derivation or review event; see data model.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Use null for unknown numerical/text values; controlled categorical Unknown only where specified. Never coerce missing to false, zero or None region.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G5. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

null for an undocumented installed feature.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.
