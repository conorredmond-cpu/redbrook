# Image capture or claim publication date

Field: `source_capture_date` | Group: research | Type: date|null

## Definition

Known capture/publication date of the specific image or source claim.

## Source and locator

Source routes: BUILDING_IMAGERY, UNIT_LISTING in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Retain provider precision and exact locator; do not replace unknown capture date with retrieval time. Source asset metadata can preserve an imprecise date in source_version while this date remains null.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G2 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

An image retrieved in November can depict an earlier roof.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
