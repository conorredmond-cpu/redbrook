# Multifamily class

Field: `multifamily_class` | Group: building | Type/units: string|null

## Definition

MF I, II or III classification under a named program rule.

Allowed values: MF I, MF II, MF III, null.

## Source and locator

- `CARRIER_RULE`: Carrier-specific rules and credit definitions. Status: `deferred`.

Exact mapping or required evidence: Versioned height/story and occupancy definitions.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Classify the individual building under multifamily_class_rule using supported building_form, unit_count and stories with story_count_basis. The reviewed Citizens reference has eligible 5+ unit bands MF I <=3, MF II 4-6, MF III >=7 stories; townhouse/rowhouse and 1-4-unit cases require separate treatment. Current rule approval is pending. Unknown inputs or visual estimates yield an unknown adopted class and, if useful, a separate candidate.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G4. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

Unknown program definition -> unknown MF class.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.

## 2026-11-30 scope extension

See [imagery, MF and unit evidence rules](../imagery-unit-enrichment.md). Additional source routes: CITIZENS_MF_REFERENCE, CITIZENS_MF_JOB_AID, CITIZENS_JULY2026_BULLETIN. Methods remain specified, not production-approved.
