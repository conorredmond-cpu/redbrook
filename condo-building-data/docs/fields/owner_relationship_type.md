# Source-reported ownership relationship

Field: `owner_relationship_type` | Group: ownership | Type: string|null

## Definition

Role actually supported by the ownership source, such as assessor-reported owner, deed grantee or cooperative titleholder/member interest.

## Source and locator

Source routes: OWNERSHIP_RECORD in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Keep unit-party links and source observations separate. Do not infer membership or occupancy from a cooperative corporation's parcel ownership. Unknown role stays unknown.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G5 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

Assessor-reported owner is distinct from a verified current deed grantee.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
