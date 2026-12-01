# Sources and acquisition plan

[Source catalog](catalog.json) separates reviewed reference documents from data sources still to select. A reviewed guide is not an acquired county file or building assessment. The [asset manifest](acquired-assets.json) now records 66 Final archives and one separately labeled Preliminary archive. The [Final inventory](inventories/2026-final/README.md) explicitly identifies the DeSoto Final-stage gap.

The DOR portal explains roll publication and prior-year requests. Inventory the actual **2026 Final** files available now; request missing prior-year files if needed. Select one authoritative Final revision per county using certification/submission evidence and preserve superseded inputs externally. Do not concatenate repeated revisions or treat the latest available preliminary file as a Final replacement. `FILE_T=R` identifies real property; Final status comes from file/submission metadata.

Public NAL column mappings follow the 2026 public user guide, which can differ from submission-layout field positions. The initial inclusion filter is DOR_UC 004/005; common-area 009 is supplemental relationship evidence. A cooperative's record structure may differ from individual condo parcels, so row counts cannot stand in for units.

Parcel GIS has its own source date. If a GIS release contains preliminary NAL attributes, use its geometry with a documented vintage comparison; do not silently replace the selected Final attribute records. Prefer county building footprints and property records when parcel geometry cannot resolve individual structures. Check source licenses and service/bulk access before acquisition; no mass-query permission or ASCE bulk interface is assumed.

At acquisition, create manifest records using the audit fields in the [field wiki](../docs/field-wiki.md): source URI, exact locator, source version, retrieval time, source SHA-256, subject/year/stage and selection reason. External storage pointers must contain no credentials or temporary signed access tokens. Retain exact code/rule pages and building reports subject to source terms; do not publish licensed manuals wholesale.

The first milestone now accounts for all 67 counties in the [county lookup](../config/counties.json), with each selected source or unresolved acquisition gap. Do not mark sources acquired until their bytes and hashes exist.


## Reproduce acquisition

Run from the corporate repository root, supplying a storage directory outside that checkout:

```text
python condo-building-data/scripts/nal_sources.py inventory --year 2026 --evidence-dir <external-evidence-dir>
python condo-building-data/scripts/nal_sources.py acquire --year 2026 --evidence-dir <external-evidence-dir>
```

The inventory command refuses to overwrite an existing snapshot. Preserve an old snapshot before a new inventory run. Acquisition may resume against the recorded manifest, preserves existing evidence bytes, and reports any failed checks. Archive contents are read without extracting member paths. These source checks do not approve G1 or replace all-row validation. The asset register is a published snapshot of the two detailed acquisition manifests; update it when additional sources are acquired.

The source CSVs in all 66 Final archives have 167 columns. DeSoto Preliminary has 165; the Final header has EXMPT_47 and EXMPT_48 in addition. The common field order matches in the checked header comparison. Use column names, not fixed positions, when implementation begins.

## Full-row source controls

[The completed source-quality report](../reports/2026-nal-quality/README.md) is distinct from the original acquisition checks. Run the following from the corporate repository root, choosing fresh report and private exception directories for each run. Preserve prior directories and run IDs; never reuse a private output directory because individual exception files are written by source key.

```text
python condo-building-data/scripts/nal_quality.py --final-evidence-dir <external-2026-final-dir> --supplemental-evidence-dir <external-preliminary-dir> --private-output-dir <fresh-external-quality-run-dir> --output-dir <fresh-report-dir> --workers 2
python condo-building-data/scripts/validate_quality_report.py
python -m unittest discover -s condo-building-data/tests -v
```

The scanner filters normalized DOR_UC 004/005 after row/key checks, counts 009 separately, retains missing attributes and flags repeated parcel keys without silently discarding them. The saved-report validator checks the committed report snapshot and its scanner hash, source lineage, row partitions and field coverage; it does not re-read raw archives or approve G1. Source hashes and directory stage selection remain frozen for the run. The [G1 packet](../docs/reviews/g1-2026-source-population.md) records the proposed decision and limits.
