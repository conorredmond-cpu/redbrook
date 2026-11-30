# Assumed opening protection

Field: `assumed_opening_protection` | Group: mitigation | Type/units: string|null

## Definition

Code-floor scenario assumption derived from the applicable opening requirement.

## Source and locator

- `PROJECT_METHOD`: Redbrook project decisions and derivation methods. Status: `project_method`.
- `CODE_TEXT`: Applicable Florida code and local amendments. Status: `to_select`.

Exact mapping or required evidence: Applicable-era requirement, component scope and approved rule ID.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Required -> assume minimum required protection with code-based-assumption status. Not required -> no protection assumed in this scenario; installed remains unknown. Conditional/Unknown -> unresolved. A separate reference_2023 context may show the 2023 requirement.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G4. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

Required for specified glazing -> assume that minimum for that scope, not protection of every opening.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.
