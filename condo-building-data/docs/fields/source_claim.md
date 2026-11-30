# Source-reported claim

Field: `source_claim` | Group: research | Type: string|null

## Definition

Exact or faithful attributed claim from a source before adopting it as a building fact.

## Source and locator

Source routes: UNIT_LISTING, COUNTY_PROPERTY in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Retain publisher, date, exact text/image locator and subject match; label transcription versus interpretation. A verified transcription does not verify the claim itself.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G2 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

A listing reports block construction; structural confirmation is pending.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
