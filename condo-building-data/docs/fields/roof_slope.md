# Roof slope

Field: `roof_slope` | Group: building | Type: number|null

## Definition

Supported roof pitch for the identified roof segment, expressed as rise per 12 horizontal units.

## Source and locator

Source routes: PERMIT_RECORD, BUILDING_IMAGERY in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Use plans, inspection or calibrated measurement. Numeric 4 means 4:12. Preserve segment scope in source_subject_scope; mixed roofs need separate observations, not one invented average. Unmeasured visual estimates go in candidate_value with the adopted value unknown.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G2 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

4 = 4:12, only if the measurement and roof segment are supported.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
