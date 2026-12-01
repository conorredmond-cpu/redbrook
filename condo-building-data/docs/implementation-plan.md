# Implementation plan

## Objective and release boundary

Create an auditable 2026 Final statewide condo/cooperative parcel master, resolve individual physical buildings, enrich location and wind references, and calculate an explicitly labeled code-floor base scenario. Preserve observed facts separately. A code minimum is a scenario assumption, not proof of installed mitigation or actual compliance.

The target population is all publicly available Florida condominium/cooperative records across 67 counties. Start with DOR use codes 004/005, then investigate county coding and cooperative representation gaps. Public-record exclusions and source omissions must be reported; completeness of public inputs does not establish completeness of confidential risks. Common-area code 009 may help link sites but is not automatically a residential unit/value contribution.

## Steps and acceptance criteria

| Step | Work and deliverable | Acceptance / dependency |
| --- | --- | --- |
| 1. Inventory and acquire | 67-county inventory of 2026 Final NAL; authoritative selected revision per county; checksums and source manifest; parcel/footprint/permit source inventory | Every county has a selected Final file or explicit gap. Verify year, final-stage metadata, schema and revision. No preliminary substitution; no combining repeated final revisions. G1 approves coverage and inclusion before production use. |
| 2. Build annual parcel master | Reproducible import/filter query; preserved source records and inclusion reasons; county control totals | Preserve parcel IDs as strings; FILE_T is R for real property, not F. Filter/use-stage metadata separately. Reconcile total rows = retained + excluded + quarantined, with duplicates and revisions accounted for. Included units/value/area controls remain traceable to source. Depends on Step 1. |
| 3. Resolve physical buildings | Versioned address normalization; geometry-supported entity resolution; parcel-building bridge; requested aggregate table; exception queue | Validate calibration cases before scaling. One parcel or one address does not prove one building. Public ID unique among resolved buildings; ambiguous collisions not silently merged. Every included parcel assigned, excluded with reason, or unresolved; allocations conserve totals and avoid duplicates. G2 approval. |
| 4. Enrich location and wind | Coordinates/quality, jurisdiction, exposure, Wind Region, 2023 FBC/ASCE reference, risk category, location speed/basis, ASCE opening statement | Review imprecise points and boundary cases. Save reports/settings and reconcile Florida/local rules. Wind Region is HVHZ/WBDR/None/Unknown with HVHZ precedence. Code exposure and carrier terrain remain separate. G3 approval before statewide application. |
| 5. Establish code-floor base | Permit-era evidence and scope; approved feature rule tables; base values for the original 12 fields plus assumed opening protection; complete lineage | Each non-unknown assumption has applicable rule, source section, inputs and approval. No retroactive 2023 upgrade; no effective-year shortcut. Keep required, assumed, installed and carrier-credit protection separate. Unresolved eligibility leaves dependent feature unknown. G4 approval before production rules run. |
| 6. Review and release | Field-level coverage report, reviewed exception dispositions, reproducible build, release manifest and audit bundle | G5 verifies source/row reconciliation, every-field wiki/provenance coverage, resolved identity uniqueness, reviewed controls and independently checked stratified cases. All critical errors resolved or held out with an explicit scope statement. Known unknowns remain visible. |

Stages 3-5 begin with a calibration set spanning condos/cooperatives, multiple counties, one-to-many and many-to-one parcel relationships, address/unit formats, low/mid/high-rise structures, and wind-region/boundary cases. This is a method-development set, not a statistically representative portfolio sample. Define its size and error tolerances after Step 1; approve before scaling. The earlier proposed ten buildings from Condo_NF are not assumed to be selected or assessed here.

## Requested first building table

Parcel IDs; standardized physical street address; city; ZIP5; actual year built; effective year built; unit count; total and average just value; total and average NAL living area; construction type when supported. Add county, assessment year, internal key, requested public ID and aggregation coverage to make it auditable.

Calculate averages per dwelling unit only when the numerator and denominator cover the same complete population. Preserve raw values and missing coverage. Multi-building parcel totals cannot be divided by building count without supported allocations. Keep just value distinct from replacement cost, and NAL effective area distinct from literal interior area.

## Original mitigation fields retained

Construction type, year built, number of stories, roof cover, roof deck attachment, wind-speed standard, wind speed, secondary water resistance, opening protection, terrain, roof shape and roof-to-wall attachment. The [wiki](field-wiki.md) identifies source routes and dependencies for each. Unknown is an acceptable disclosed result, not an excuse to fabricate a value.

## Release deliverables

1. Source inventory, immutable external input archive and checksum manifest.
2. Annual parcel master, building table and parcel-building crosswalk, with uncertainty/coverage reports.
3. Location/2023 reference table and saved wind evidence.
4. Observed and code-floor value tables, approved rules and value-level provenance.
5. Every-field wiki, exception decisions, gate approvals and reproducible release record.

## Deferred work

Likely-scenario enhancements, full premium/rating engine, commercial carrier selection, AAIS loss-cost research and actuarial explanation of Citizens' numerical factors. Citizens HO-6 remains prior program context; the July 2026 packet is supporting research, not a complete executable rater or confirmation of all later amendments. Do not attribute numerical factors to ARA 2024 without demonstrated evidence.

## Execution status — 2026-11-29

Inventory, acquisition and full-row validation are complete for 66 Final archives; DeSoto Preliminary remains separate. Final inputs contain 1,663,402 source-coded 004/005 candidates, with no structural/key quarantines or duplicate parcel keys found. [G1 review packet](reviews/g1-2026-source-population.md) documents field missingness and unresolved coding/coverage limits. RED-92 is in review; no G1 approval, production parcel master or building assessment is claimed.

## Imagery and unit scope extension — 2026-11-30

After building identity, add [dated imagery and matched unit-listing evidence](imagery-unit-enrichment.md) for construction, stories, roof shape and slope. Derive the program-specific MF class only after supported unit count, building form and story conventions. Candidate estimates stay outside adopted facts and the code-floor base.

Add subsequent building-specific unit-numbering/floor calibration and a later unit-to-owner database with source dates and relationship history. These future unit/ownership deliverables do not block the first building/code-floor release. No photos, listings, unit floors or owners were assessed by this scope addition; G1 remains pending.

## Ground-level layout addition — 2026-12-01

Extend imagery research and unit-floor reconciliation with [ground-level use/enclosure and the lowest residential physical level](imagery-unit-enrichment.md#ground-level-use-and-lowest-residential-level). Distinguish lobby/parking/mixed/residential uses and marketed floor labels; preserve uncertainty and require G2 review. These are future flood-analysis inputs, not measured elevation or a flood-rating conclusion.
