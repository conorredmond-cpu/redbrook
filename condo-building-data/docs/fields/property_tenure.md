# Property ownership form

Field: `property_tenure` | Group: unit | Type: string|null

## Definition

Supported condominium, cooperative or other ownership form of the linked record.

## Source and locator

Source routes: DOR_GUIDE_2026, OWNERSHIP_RECORD in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Preserve source classification and legal-record scope. Tenure does not determine physical building form or imply that each cooperative dwelling has a separate parcel/deed.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G5 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

A cooperative titleholder and individual member interest are different record roles.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
