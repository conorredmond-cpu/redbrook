# Private exception reason

Field: `reason` | Group: source_quality | Type: string

## Definition

Machine-readable explanation for a row or field exception in external evidence storage.

## Source and locator

External quality-run directory, county/year/stage exception JSONL; join the filename to the [acquisition manifest](../../sources/acquired-assets.json) and [county control](../../reports/2026-nal-quality/county-controls.json). Source meanings: DOR_GUIDE_2026 and PROJECT_METHOD in the [catalog](../../sources/catalog.json).

## Derivation

Emit a structural/key mismatch, duplicate_parcel_key_requires_group_review or invalid_field_value as applicable. One row may have multiple reason entries; do not count exception-log lines as distinct affected records. For invalid_field_value, source_column identifies the affected field. Missing values are counted in field profiles without individual exception entries.

## Evidence, missing values and review

This is an internal audit locator, not a building characteristic. Private exception entries contain row_number, parcel_id, source_use_code, reason and source_column; each has a wiki. Empty logs mean no logged exception of the implemented types, not complete physical evidence. Source missingness remains visible in aggregate field profiles. Review status and G1 approval remain pending.

## Worked example

One row with both a county and year mismatch has two log entries and one quarantined-row count.

## Implementation and history

[nal_quality.py](../../scripts/nal_quality.py), version nal-quality-0.1.0, implemented 2026-11-29. [Tests](../../tests/test_nal_quality.py) cover invalid fields, metadata, duplicates and logical CSV records. These files remain outside public Git.
