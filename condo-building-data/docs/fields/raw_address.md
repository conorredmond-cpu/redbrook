# Original physical address

Field: `raw_address` | Group: identity | Type/units: object

## Definition

Unmodified physical street, supplemental address, city and ZIP source values.

## Source and locator

- `DOR_GUIDE_2026`: [2026 public NAL, SDF and NAP user guide](https://www.floridarevenue.com/property/dataportal/Documents/PTO%20Data%20Portal/User%20Guides/2026%20Users%20guide%20and%20quick%20reference/2026_NAL_SDF_NAP_Users_Guide.pdf). Status: `reference_reviewed`.

Exact mapping or required evidence: PHY_ADDR1, PHY_ADDR2, PHY_CITY, PHY_ZIPCD; fields 99-102.

Reference documents have been identified where marked reviewed. No building value or input file has been assessed by this scope setup. Sources marked to_select/deferred require an exact URL, version and locator before use.

## Derivation

Preserve input strings as a single source-address object. Do not replace physical address with owner mailing address.

## Evidence, missing values and review

Keep source-reported facts, scenario assumptions and carrier rules in separate contexts. Every substantive value, including unknown, carries the shared [provenance fields](../data-model.md). Unknown never means the feature is absent. For derived values, retain input coverage and uncertainty; transformations do not improve evidence strength. Metadata records the audit event without requiring recursive metadata about itself.

Missing, conflicting, ambiguous-scope or unsupported evidence follows [manual review](../manual-review.md), primarily G2. Do not silently choose a conflicting value. If unresolved, retain unknown and explain which dependent assignments are blocked.

## Worked example

Synthetic: PHY_ADDR1=100 EXAMPLE ST APT 2; PHY_ADDR2 empty.

Examples are synthetic or methodological, not assessed buildings.

## Implementation and history

Method version: 0.1.0. Status: specified, not implemented or production-approved. Initial entry: 2026-11-29. Reviewer and approval date: unassigned/pending. Add the implemented query/rule path, exact input evidence and validation result before production approval; retain revisions in Git.
