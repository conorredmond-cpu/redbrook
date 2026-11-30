# Building form

Field: `building_form` | Group: building | Type: string|null

## Definition

Supported physical form, such as apartment-style, townhouse or rowhouse.

## Source and locator

Source routes: PERMIT_RECORD, COUNTY_PROPERTY, BUILDING_IMAGERY in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Use building-specific plans/records and appropriate imagery. Do not infer physical form from condominium ownership or association name. Resolve this input before applying program exceptions.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G2 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

A condominium ownership label does not decide townhouse table treatment.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
