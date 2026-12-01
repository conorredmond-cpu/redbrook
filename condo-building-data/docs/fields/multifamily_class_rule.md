# MF classification rule reference

Field: `multifamily_class_rule` | Group: building | Type: string|null

## Definition

Named program, manual/rule, version and applicability used for MF class.

## Source and locator

Source routes: CITIZENS_MF_REFERENCE, CARRIER_RULE in the [catalog](../../sources/catalog.json). The [imagery/unit specification](../imagery-unit-enrichment.md) defines source matching and limitations. No value is populated here; select exact source, date, version and locator before implementation.

## Derivation

Reference the approved rule and effective edition plus unit-count, building-form and story input records. The reviewed Citizens reference uses 5+ eligible units and story bands <=3, 4-6, >=7; current applicability and exceptions remain subject to G4.

## Evidence, missing values and review

Retain [shared value provenance](../data-model.md), raw evidence and unknowns. Research candidates remain separate from adopted facts and code-floor assumptions. Gate G4 governs review; no gate approval or building/unit/owner assessment is recorded. Unit and owner source records remain outside public Git. Confidence and human review do not upgrade unsupported evidence.

## Worked example

Citizens PRM Rule 304.C.2 plus documented townhouse exception review.

Synthetic example, not an assessed property or owner.

## Implementation and history

Specified 2026-11-30, imagery-units-scope-0.1.0. Not implemented or production-approved. Add the implemented query, source mappings, tests, calibration evidence and decision before release.
