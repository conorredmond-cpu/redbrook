# Reported unit floor label

Field: `unit_floor_label` | Group: unit | Type: string|null

## Definition

Source-reported marketed or official floor label for a unit.

## Source and locator

Source routes: CONDO_PLAN, UNIT_LISTING in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Retain labels such as 12, PH or mezzanine with source attribution. Distinguish a unit's internal levels from its location in the building. Do not equate this field with physical ordinal.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G2 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

PH2 does not provide a numeric physical floor.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
