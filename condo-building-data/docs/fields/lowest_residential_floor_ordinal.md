# Lowest residential physical level

Field: `lowest_residential_floor_ordinal` | Group: building | Type: integer|null

## Definition

Lowest physical level containing a dwelling unit, under the same building-specific convention as unit_floor_ordinals.

## Source and locator

Use PERMIT_RECORD, CONDO_PLAN, COUNTY_PROPERTY, BUILDING_IMAGERY and UNIT_LISTING in the [source catalog](../../sources/catalog.json). PROJECT_METHOD defines physical ordinals. Match the individual building and level; retain exact plan/page/image locator, source capture date, source_subject_scope and [shared provenance](../data-model.md). No building value is populated by this scope update.

## Derivation

Use a supported floor-use schedule or reconciled unit/plan evidence to identify the lowest level with residential units. Adopt the minimum ordinal only when lower-level coverage is sufficient to rule out lower dwellings; a partial listing sample is insufficient. Preserve below-grade negative ordinals where supported, no zero, and resolve split levels first. Lobby, parking and common amenities are not dwelling units. Keep null if unresolved; this ordinal is not measured height, elevation or an NFIP lowest-floor designation.

## Evidence, missing values and review

Follow [ground-level evidence rules](../imagery-unit-enrichment.md#ground-level-use-and-lowest-residential-level). G2 reviews mixed use, obscured levels, basements, sloping grade and conflicting labels. Photo/listing estimates remain research candidates; source assertions and adopted facts stay separate. Unknown does not mean there are no ground-level homes. No flood-loss reduction or carrier credit follows automatically from these fields.

## Worked example

Physical level 1 is lobby/parking, level 2 parking, and homes begin on physical level 3: 3, even if listings call it floor 1.

Synthetic example; no property assessed.

## Implementation and history

Specified 2026-12-01, ground-level-scope-0.1.0. Not implemented or approved for production. RED-105 covers building evidence and RED-107 reconciles unit floors. All existing gates remain pending.
