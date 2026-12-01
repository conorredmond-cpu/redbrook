# Source-reported owner name

Field: `owner_name_raw` | Group: ownership | Type: string|null

## Definition

Party name exactly as reported by the dated ownership source.

## Source and locator

Source routes: OWNERSHIP_RECORD in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Retain multiple parties and source identifiers; do not merge by name alone. Store outside public Git. A name does not establish residency, current legal title or beneficial ownership.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G5 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

Two equal name strings are not automatically the same person.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
