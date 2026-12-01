# Candidate confidence assessment

Field: `candidate_confidence` | Group: research | Type: string|null

## Definition

Qualitative unassessed/low/medium/high assessment of candidate support under a documented method.

## Source and locator

Source routes: PROJECT_METHOD in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Record rationale, visibility and independent-source support. Treat as an uncalibrated qualitative assessment, never a probability or permission to promote an estimate to fact.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G2 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

High visibility of a roof outline does not reveal hidden connections.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
