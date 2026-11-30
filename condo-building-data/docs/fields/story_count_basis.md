# Story-count convention

Field: `story_count_basis` | Group: building | Type: string|null

## Definition

Explicit convention used to count a building's stories.

## Source and locator

Source routes: PERMIT_RECORD, COUNTY_PROPERTY, CARRIER_RULE in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Record treatment of above/below-grade levels, parking/podium, mezzanine and rooftop structures and the applicable program rule. Keep residential floors and carrier story counts distinct where conventions differ.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G2 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

Seven visible levels with two parking levels requires a stated counting convention.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
