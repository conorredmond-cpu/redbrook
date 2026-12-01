# Unit-numbering rule reference

Field: `unit_floor_rule` | Group: unit | Type: string|null

## Definition

Versioned building/tower/wing-specific rule or explicit schedule linking unit labels to floors.

## Source and locator

Source routes: CONDO_PLAN, UNIT_LISTING, PROJECT_METHOD in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Validate against independent known unit-floor examples or an authoritative schedule; review held-out cases and exceptions before propagation. Store rule version in every assignment; no universal first-digit shortcut.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G2 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

1204 is mapped only after the specific building's numbering pattern is validated.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
