# Ownership observation as-of date

Field: `ownership_as_of` | Group: ownership | Type: date|null

## Definition

Date to which the source ownership statement applies, when known.

## Source and locator

Source routes: OWNERSHIP_RECORD, DOR_GUIDE_2026 in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Distinguish assessment vintage, deed execution/recording and retrieval dates. Preserve source chronology and superseded observations; do not claim ownership is current solely because a record was retrieved today.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G5 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

A 2026 tax-roll name is labeled to its source vintage, not assumed current after a sale.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
