# Valid source-value sum

Field: `valid_value_sum` | Group: source_quality | Type: decimal string|null

## Definition

Exact sum of valid numeric values for NO_RES_UNTS, JV or TOT_LVG_AREA in the specified cohort.

## Source and locator

Exact source hashes and versions: [Final manifest](../../sources/inventories/2026-final/counties.json), [separate Preliminary manifest](../../sources/inventories/2026-preliminary-supplemental/counties.json). NAL source meanings follow `DOR_GUIDE_2026` in the [catalog](../../sources/catalog.json). The [quality report](../../reports/2026-nal-quality/README.md) identifies the county, source stage, column/cohort and rule version for each metric.

## Derivation

Sum with decimal arithmetic, before building resolution or duplicate decisions. Report missing/invalid coverage beside it. Null if the field is not summable or no valid value exists; an actual zero sum remains zero. This is a source control, not a replacement-cost or verified exposure total.

## Evidence, missing values and review

Verified here means a reproducible computation on the frozen source bytes; it does not prove a building condition. Failed file scans publish unknown counts instead of partial results presented as complete. Final and Preliminary cohorts are never pooled. Missing data, invalid attributes, repeated keys and coverage gaps remain visible for G1; no human gate approval has been recorded.

## Worked example

Valid JV 100000 plus 200000 gives 300000; a third missing value is separately disclosed.

## Implementation and history

Implemented in [nal_quality.py](../../scripts/nal_quality.py), nal-quality-0.1.0, on 2026-11-29. [Boundary tests](../../tests/test_nal_quality.py) cover row accounting, missing/zero distinctions, invalid metadata, duplicate keys and multiline CSV. Raw source rows and parcel-level exceptions remain outside public Git. Reviewer and G1 approval: pending.
