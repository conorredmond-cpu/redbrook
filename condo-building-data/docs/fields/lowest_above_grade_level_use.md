# Lowest above-grade level use

Field: `lowest_above_grade_level_use` | Group: building | Type: string

## Definition

Use of the ground/lowest above-grade physical level of the individual building, independent of marketed floor numbering.

Allowed values: residential, lobby, parking, mixed, other, open_unoccupied, unknown.

## Source and locator

Use PERMIT_RECORD, CONDO_PLAN, COUNTY_PROPERTY, BUILDING_IMAGERY and UNIT_LISTING in the [source catalog](../../sources/catalog.json). PROJECT_METHOD defines physical ordinals. Match the individual building and level; retain exact plan/page/image locator, source capture date, source_subject_scope and [shared provenance](../data-model.md). No building value is populated by this scope update.

## Derivation

Identify physical level 1 under the documented building convention, including ground-level parking/access beneath an elevated structure. Classify residential, lobby, parking, mixed, other, open_unoccupied or unknown using matched plans, property records and dated views. A lobby plus garage is mixed; preserve components in source_subject_scope/source_claim. A visible garage entrance alone does not establish the whole level. Resolve sloping-grade/split-level ambiguity or retain unknown.

## Evidence, missing values and review

Follow [ground-level evidence rules](../imagery-unit-enrichment.md#ground-level-use-and-lowest-residential-level). G2 reviews mixed use, obscured levels, basements, sloping grade and conflicting labels. Photo/listing estimates remain research candidates; source assertions and adopted facts stay separate. Unknown does not mean there are no ground-level homes. No flood-loss reduction or carrier credit follows automatically from these fields.

## Worked example

Parking and an enclosed lobby share the ground level: mixed, with both components recorded.

Synthetic example; no property assessed.

## Implementation and history

Specified 2026-12-01, ground-level-scope-0.1.0. Not implemented or approved for production. RED-105 covers building evidence and RED-107 reconciles unit floors. All existing gates remain pending.
