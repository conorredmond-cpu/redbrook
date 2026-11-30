# Sources and acquisition plan

[Source catalog](catalog.json) separates reviewed reference documents from data sources still to select. A reviewed guide is not an acquired county file or building assessment. The manifest currently contains no acquired data assets.

The DOR portal explains roll publication and prior-year requests. Inventory the actual **2025 Final** files available now; request missing prior-year files if needed. Select one authoritative Final revision per county using certification/submission evidence and preserve superseded inputs externally. Do not concatenate repeated revisions or treat the latest available preliminary file as a Final replacement. `FILE_T=R` identifies real property; Final status comes from file/submission metadata.

Public NAL column mappings follow the 2025 public user guide, which can differ from submission-layout field positions. The initial inclusion filter is DOR_UC 004/005; common-area 009 is supplemental relationship evidence. A cooperative's record structure may differ from individual condo parcels, so row counts cannot stand in for units.

Parcel GIS has its own source date. If 2025 GIS contains preliminary NAL attributes, use its geometry with a documented vintage comparison; do not silently replace the selected Final attribute records. Prefer county building footprints and property records when parcel geometry cannot resolve individual structures. Check source licenses and service/bulk access before acquisition; no mass-query permission or ASCE bulk interface is assumed.

At acquisition, create manifest records using the audit fields in the [field wiki](../docs/field-wiki.md): source URI, exact locator, source version, retrieval time, source SHA-256, subject/year/stage and selection reason. External storage pointers must contain no credentials or temporary signed access tokens. Retain exact code/rule pages and building reports subject to source terms; do not publish licensed manuals wholesale.

First milestone: account for all 67 counties in the [county lookup](../config/counties.json), with each selected source or unresolved acquisition gap. Do not mark sources acquired until their bytes and hashes exist.
