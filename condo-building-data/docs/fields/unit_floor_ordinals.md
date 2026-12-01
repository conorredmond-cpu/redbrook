# Physical floors occupied by unit

Field: `unit_floor_ordinals` | Group: unit | Type: array of integers|null

## Definition

Supported physical level ordinals occupied by the unit under its approved building-specific convention.

## Source and locator

Source routes: CONDO_PLAN, PERMIT_RECORD in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

First above-grade physical level is 1; below-grade levels are -1, -2; no zero. Include above-grade podium/parking in physical order. Resolve grade and split levels first, retain all levels of multi-level units, and keep unknown as null. Marketing labels may skip numbers.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G2 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

A duplex spanning physical levels 11 and 12 has [11, 12].

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
