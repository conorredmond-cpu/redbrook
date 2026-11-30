# Stable unit key

Field: `unit_key` | Group: unit | Type: string|null

## Definition

Internal identifier for one resolved unit linked to its building_key.

## Source and locator

Source routes: PROJECT_METHOD, CONDO_PLAN in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Preserve raw source identifiers and aliases. Distinguish identical labels in different buildings/towers; uncertain matches remain unresolved. Do not equate a parcel record with one unit automatically.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G2 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

Tower A unit 101 and Tower B unit 101 have different keys.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
