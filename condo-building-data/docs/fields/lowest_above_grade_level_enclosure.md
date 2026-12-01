# Lowest above-grade level enclosure

Field: `lowest_above_grade_level_enclosure` | Group: building | Type: string

## Definition

Observed enclosure of the same ground/lowest above-grade physical level: open, partially enclosed, enclosed or unknown.

Allowed values: open, partially_enclosed, enclosed, unknown.

## Source and locator

Use PERMIT_RECORD, CONDO_PLAN, COUNTY_PROPERTY, BUILDING_IMAGERY and UNIT_LISTING in the [source catalog](../../sources/catalog.json). PROJECT_METHOD defines physical ordinals. Match the individual building and level; retain exact plan/page/image locator, source capture date, source_subject_scope and [shared provenance](../data-model.md). No building value is populated by this scope update.

## Derivation

Record enclosure separately from use, with visible extent and date. An open parking area alongside an enclosed lobby can be partially_enclosed when the overall level is adequately documented. Obscured or incomplete views remain candidates or unknown. This descriptive field does not establish compliant flood openings, breakaway walls, floodproofing or a regulatory lowest-floor determination.

## Evidence, missing values and review

Follow [ground-level evidence rules](../imagery-unit-enrichment.md#ground-level-use-and-lowest-residential-level). G2 reviews mixed use, obscured levels, basements, sloping grade and conflicting labels. Photo/listing estimates remain research candidates; source assertions and adopted facts stay separate. Unknown does not mean there are no ground-level homes. No flood-loss reduction or carrier credit follows automatically from these fields.

## Worked example

A garage can be open or enclosed; parking use does not decide enclosure.

Synthetic example; no property assessed.

## Implementation and history

Specified 2026-12-01, ground-level-scope-0.1.0. Not implemented or approved for production. RED-105 covers building evidence and RED-107 reconciles unit floors. All existing gates remain pending.
