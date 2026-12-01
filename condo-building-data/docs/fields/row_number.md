# Private logical record locator

Field: `row_number` | Group: source_quality | Type: integer

## Definition

Logical CSV record number in a private exception log, with the header numbered one.

## Source and locator

External quality-run directory, county/year/stage exception JSONL; join the filename to the [acquisition manifest](../../sources/acquired-assets.json) and [county control](../../reports/2026-nal-quality/county-controls.json). Source meanings: DOR_GUIDE_2026 and PROJECT_METHOD in the [catalog](../../sources/catalog.json).

## Derivation

Count CSV records rather than physical lines; a quoted multiline record consumes one number. Combine with the source hash and member from the county control. Keep this locator outside public reports.

## Evidence, missing values and review

This is an internal audit locator, not a building characteristic. Private exception entries contain row_number, parcel_id, source_use_code, reason and source_column; each has a wiki. Empty logs mean no logged exception of the implemented types, not complete physical evidence. Source missingness remains visible in aggregate field profiles. Review status and G1 approval remain pending.

## Worked example

The first data record is 2, even if a later address spans several physical lines.

## Implementation and history

[nal_quality.py](../../scripts/nal_quality.py), version nal-quality-0.1.0, implemented 2026-11-29. [Tests](../../tests/test_nal_quality.py) cover invalid fields, metadata, duplicates and logical CSV records. These files remain outside public Git.
