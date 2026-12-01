# Reported zero values

Field: `zero_value_count` | Group: source_quality | Type: integer|null

## Definition

Nonblank numeric zero strings among profiled values.

## Source and locator

Exact source hashes and versions: [Final manifest](../../sources/inventories/2026-final/counties.json), [separate Preliminary manifest](../../sources/inventories/2026-preliminary-supplemental/counties.json). NAL source meanings follow `DOR_GUIDE_2026` in the [catalog](../../sources/catalog.json). The [quality report](../../reports/2026-nal-quality/README.md) identifies the county, source stage, column/cohort and rule version for each metric.

## Derivation

Count source zero independently of validity. Zero units/value/area can pass numeric syntax; zero construction/year values fail their semantic rules. Never convert a blank to zero.

## Evidence, missing values and review

Verified here means a reproducible computation on the frozen source bytes; it does not prove a building condition. Failed file scans publish unknown counts instead of partial results presented as complete. Final and Preliminary cohorts are never pooled. Missing data, invalid attributes, repeated keys and coverage gaps remain visible for G1; no human gate approval has been recorded.

## Worked example

A year of 0000 is both a reported zero and an invalid construction year.

## Implementation and history

Implemented in [nal_quality.py](../../scripts/nal_quality.py), nal-quality-0.1.0, on 2026-11-29. [Boundary tests](../../tests/test_nal_quality.py) cover row accounting, missing/zero distinctions, invalid metadata, duplicate keys and multiline CSV. Raw source rows and parcel-level exceptions remain outside public Git. Reviewer and G1 approval: pending.
