# Private source parcel identifier

Field: `parcel_id` | Group: source_quality | Type: string|null

## Definition

A single source PARCEL_ID carried only in private source exception records.

## Source and locator

External quality-run directory, county/year/stage exception JSONL; join the filename to the [acquisition manifest](../../sources/acquired-assets.json) and [county control](../../reports/2026-nal-quality/county-controls.json). Source meanings: DOR_GUIDE_2026 and PROJECT_METHOD in the [catalog](../../sources/catalog.json).

## Derivation

Trim surrounding whitespace only; preserve leading zeros and punctuation. Null for an unparseable-width record. County, year and source archive come from the exception filename and matching manifest. Never publish these records in Git.

## Evidence, missing values and review

This is an internal audit locator, not a building characteristic. Private exception entries contain row_number, parcel_id, source_use_code, reason and source_column; each has a wiki. Empty logs mean no logged exception of the implemented types, not complete physical evidence. Source missingness remains visible in aggregate field profiles. Review status and G1 approval remain pending.

## Worked example

0001 remains distinct from 1.

## Implementation and history

[nal_quality.py](../../scripts/nal_quality.py), version nal-quality-0.1.0, implemented 2026-11-29. [Tests](../../tests/test_nal_quality.py) cover invalid fields, metadata, duplicates and logical CSV records. These files remain outside public Git.
