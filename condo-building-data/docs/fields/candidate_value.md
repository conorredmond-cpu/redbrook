# Research candidate value

Field: `candidate_value` | Group: research | Type: string|number|boolean|null

## Definition

A proposed value or range for the field identified by field_id, separate from its adopted value.

## Source and locator

Source routes: PROJECT_METHOD, BUILDING_IMAGERY, UNIT_LISTING in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Use research_candidate context for photo/listing inference; adopted value remains unknown unless supported. Preserve method, inputs, confidence and review. Candidate estimates cannot automatically enter base_code_floor or the deferred likely scenario.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G2 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

Possible masonry is retained as a candidate while structural construction remains unknown.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
