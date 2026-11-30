# Other-use row count

Field: `excluded_row_count` | Group: source_quality | Type: integer|null

## Definition

Structurally valid source rows with use codes outside 004/005.

## Source and locator

Exact source hashes and versions: [Final manifest](../../sources/inventories/2026-final/counties.json), [separate Preliminary manifest](../../sources/inventories/2026-preliminary-supplemental/counties.json). NAL source meanings follow `DOR_GUIDE_2026` in the [catalog](../../sources/catalog.json). The [quality report](../../reports/2026-nal-quality/README.md) identifies the county, source stage, column/cohort and rule version for each metric.

## Derivation

Count every valid noncandidate use, including 009. Exclusion from the residential candidate count is not proof there are no miscoded condo/cooperative records.

## Evidence, missing values and review

Verified here means a reproducible computation on the frozen source bytes; it does not prove a building condition. Failed file scans publish unknown counts instead of partial results presented as complete. Final and Preliminary cohorts are never pooled. Missing data, invalid attributes, repeated keys and coverage gaps remain visible for G1; no human gate approval has been recorded.

## Worked example

A valid 009 row is excluded from candidates but counted separately as common-area evidence.

## Implementation and history

Implemented in [nal_quality.py](../../scripts/nal_quality.py), nal-quality-0.1.0, on 2026-11-29. [Boundary tests](../../tests/test_nal_quality.py) cover row accounting, missing/zero distinctions, invalid metadata, duplicate keys and multiline CSV. Raw source rows and parcel-level exceptions remain outside public Git. Reviewer and G1 approval: pending.
