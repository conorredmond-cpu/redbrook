# Original unit label

Field: `unit_label_raw` | Group: unit | Type: string|null

## Definition

Unit/apartment identifier exactly as supplied by its source.

## Source and locator

Source routes: DOR_GUIDE_2026, UNIT_LISTING, CONDO_PLAN in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Extract from either address line or a dedicated field while retaining the full raw address. Preserve leading zeros, letters and tower/building tokens; do not derive a floor from this label alone.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G2 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

A-0204 remains the original label.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
