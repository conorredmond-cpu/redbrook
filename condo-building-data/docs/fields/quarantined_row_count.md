# Quarantined source row count

Field: `quarantined_row_count` | Group: source_quality | Type: integer|null

## Definition

Rows that cannot enter the candidate/other-use partition because of structural or key metadata problems.

## Source and locator

Exact source hashes and versions: [Final manifest](../../sources/inventories/2026-final/counties.json), [separate Preliminary manifest](../../sources/inventories/2026-preliminary-supplemental/counties.json). NAL source meanings follow `DOR_GUIDE_2026` in the [catalog](../../sources/catalog.json). The [quality report](../../reports/2026-nal-quality/README.md) identifies the county, source stage, column/cohort and rule version for each metric.

## Derivation

Count each affected row once even when several checks fail: wrong row width, county, year, FILE_T, submission ID, missing parcel ID or invalid land-use code. Field-level missing features do not quarantine the entire risk.

## Evidence, missing values and review

Verified here means a reproducible computation on the frozen source bytes; it does not prove a building condition. Failed file scans publish unknown counts instead of partial results presented as complete. Final and Preliminary cohorts are never pooled. Missing data, invalid attributes, repeated keys and coverage gaps remain visible for G1; no human gate approval has been recorded.

## Worked example

One row with wrong county and year contributes one quarantined row.

## Implementation and history

Implemented in [nal_quality.py](../../scripts/nal_quality.py), nal-quality-0.1.0, on 2026-11-29. [Boundary tests](../../tests/test_nal_quality.py) cover row accounting, missing/zero distinctions, invalid metadata, duplicate keys and multiline CSV. Raw source rows and parcel-level exceptions remain outside public Git. Reviewer and G1 approval: pending.
