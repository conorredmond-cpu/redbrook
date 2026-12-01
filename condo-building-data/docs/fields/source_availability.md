# Source availability

Field: `source_availability` | Group: source_inventory | Type: enum

## Definition

Availability of a county/year/Final candidate in the checked publisher listing.

## Source and locator

`DOR_LIVE_NAL_DIRECTORY`: [DOR public directory](https://www.floridarevenue.com/property/Pages/DataPortal_RequestAssessmentRollGISData.aspx), exact directory metadata and SHA-256 snapshot in [listing evidence](../../sources/inventories/2026-final/listing-evidence.json). `DOR_GUIDE_2026`: [2026 public NAL user guide](https://www.floridarevenue.com/property/dataportal/Documents/PTO%20Data%20Portal/User%20Guides/2026%20Users%20guide%20and%20quick%20reference/2026_NAL_SDF_NAP_Users_Guide.pdf). Archive metadata appears in [county inventory](../../sources/inventories/2026-final/counties.json).

## Derivation

candidate_found requires one matching name/code/year/path. multiple_candidates requires review. not_listed is a directory coverage gap, not proof a file does not exist elsewhere.

## Evidence, missing values and review

These are source-audit records, not verified building characteristics. Unknown/unavailable files remain null and explicit gaps. No preliminary or alternate-year substitution. G1 requires source coverage and inclusion review before production use; acquisition checks do not approve G1. Source SHA-256 belongs to the exact archive after download, while the directory snapshot has its own separate checksum.

## Worked example

candidate_found

## Implementation and history

Implemented in [nal_sources.py](../../scripts/nal_sources.py), version nal-sources-0.1.0, on 2026-11-29. Boundary checks in [source tests](../../tests/test_nal_sources.py). Production reviewer and G1 approval remain pending.
