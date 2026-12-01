# G1 review: 2026 NAL sources and candidate population

Prepared 2026-11-29 (America/Chicago). **Status: ready for review; no approval recorded.** This packet covers source selection and the initial 004/005 candidate population. It does not approve building matches, mitigation facts or a complete statewide release.

## Proposed decision

Approve a limited-coverage next step: build the annual parcel master from the **66 acquired 2026 Final county files**, keeping DeSoto Preliminary as a separately labeled supplement. Retain all valid 004/005 candidates despite missing features. Preserve 009 as separate relationship evidence with no automatic residential contribution. Carry unresolved coding coverage and missing fields forward explicitly. Do not label the result complete statewide coverage or treat the 605 Preliminary candidates as Final.

This is the agreed G1 source/population gate. The project owner must accept the limited coverage and inclusion treatment before dependent production import. The automated checks below provide the technical evidence; they are not an independent reviewer signature.

## Source coverage and reconciliation

| Source controls | 66 Final counties | DeSoto Preliminary only |
| --- | ---: | ---: |
| All source records | 11,092,084 | 20,199 |
| 004 condominium candidates | 1,615,917 | 605 |
| 005 cooperative candidates | 47,485 | 0 |
| 004 + 005 candidates | 1,663,402 | 605 |
| Other-use records | 9,428,682 | 19,594 |
| 009 common-area records (already included in other-use records) | 164,737 | 26 |
| Quarantined structural/key records | 0 | 0 |
| Extra records with repeated parcel keys | 0 | 0 |

All 67 acquired archives matched their acquisition SHA-256 and completed strict UTF-8 CSV parsing and ZIP CRC-on-read. Every logical source row reconciles to candidate, excluded use or quarantine. County, assessment year, real-property record type, submission ID, nonblank parcel ID and use-code format checks found no exceptions. No repeated parcel keys were found within a county/year/stage source. This does not rule out the same physical building represented by multiple parcels.

Final headers contain 167 fields; DeSoto Preliminary has 165. Mapping is by header name. Final/Preliminary status comes from the publisher directory and acquisition evidence, not FILE_T (which is R). The observed RS_ID is checked for consistency, not asserted to be certification or post-VAB finality. Only one publisher-listed Final candidate per selected county was present in the frozen inventory; no superseded revisions were concatenated.

## Field coverage among the 1,663,402 Final candidates

| Source field | Missing | Missing % | Invalid under implemented checks | Reported zeros |
| --- | ---: | ---: | ---: | ---: |
| Actual year built (ACT_YR_BLT) | 5,246 | 0.32% | 0 | 0 |
| Effective year built (EFF_YR_BLT) | 5,225 | 0.31% | 0 | 0 |
| Reported residential units (NO_RES_UNTS) | 9,828 | 0.59% | 0 | 0 |
| Just value (JV) | 0 | 0.00% | 0 | 482 |
| NAL effective living/usable area (TOT_LVG_AREA) | 7,413 | 0.45% | 0 | 0 |
| Construction class (CONST_CLASS) | 781,846 | 47.00% | 0 | 0 |
| Physical address line 1 (PHY_ADDR1) | 1,448 | 0.09% | 0 | 0 |
| Physical address line 2 (optional) (PHY_ADDR2) | 1,400,285 | 84.18% | 0 | 0 |
| Physical city (PHY_CITY) | 2,090 | 0.13% | 0 | 0 |
| Physical ZIP5 (PHY_ZIPCD) | 2,397 | 0.14% | 0 | 0 |

Missing construction class is an enrichment gap, not proof of deficient reporting: guide field 47 requires this class for specified nonresidential property and allows blanks when not applicable. A populated predominant-structure class still does not establish every physical building's materials or an AIR code. Missing optional address line 2 is not itself a defect; unit/building tokens may instead appear in line 1.

These are column-level counts and overlap; do not add them to obtain distinct affected records. No defaults have been applied. Numeric/year/code/ZIP checks test the documented rules, not physical truth, postal deliverability, correct unit allocation or code compliance. All 605 DeSoto Preliminary candidates have populated values for the other nine profiled columns; their optional second address line is blank.

## Numeric source controls before building resolution

| Source cohort | Sum of reported units | Sum of just value ($) | Sum of NAL effective area (sq ft) |
| --- | ---: | ---: | ---: |
| 66 Final: condos | 1,609,613 | 601,345,527,434 | 2,011,568,267 |
| 66 Final: cooperatives | 45,499 | 8,789,627,141 | 46,166,044 |
| DeSoto Preliminary: condos | 605 | 88,502,139 | 754,040 |

These sums contain only available valid source values; missing coverage is above and by county/cohort in the field controls. They are not verified unique dwelling-unit totals, building totals, replacement costs or insured values. No per-unit average is approved from mismatched numerator/denominator coverage. The Final data includes a cooperative record reporting 334 units and condominium records reporting more than one unit (maximum 82); record count cannot replace NO_RES_UNTS.

## Exceptions, limits and downstream handling

| Finding | Required handling / owner step |
| --- | --- |
| DeSoto Final not in the frozen Final listing | RED-104 remains open until an explicit G1 coverage disposition or a validated Final replacement. Keep Preliminary separate; do not claim 67-county Final coverage. |
| 13 Final counties have zero 004/005 candidates | A zero in the selected source is not proof the county has no condominium/cooperative risks. Preserve the county control and investigate assessor coding/coverage during parcel and GIS calibration. |
| Cooperative and condominium records can report multiple units | RED-93 preserves each source record and reported units. RED-95/96 resolve parcel-to-building relationships and allocate without double counting. |
| Missing units, area, year, address or construction information | Preserve candidates and raw blanks. RED-93/94 produce affected-record queues; RED-95/96 resolve only with evidence. Dependent averages/features stay unknown if coverage cannot be matched. |
| 482 candidates report zero JV | Retain a reported zero separately from missing. Review at allocation/valuation calibration before treating it as an exposure value. |
| 164,737 Final common-area records | Preserve separately as relationship evidence. Do not add their units/value/area to residential totals without a reviewed linkage and contribution rule at G2. |
| Potential assessor miscoding or non-public records | Current inclusion is source-coded 004/005 only. Cross-county semantic completeness is unresolved. Any proposed inclusion override requires supporting evidence, a versioned rule and renewed G1 review. |

Zero-candidate Final counties: Baker, Calhoun, Gadsden, Gilchrist, Hamilton, Hardee, Jackson, Jefferson, Lafayette, Liberty, Madison, Suwannee, Washington.

County-specific coding exceptions have been identified as an unresolved coverage risk; no county-by-county external assessor verification or independent physical-building sample has been completed. The earlier Condo_NF ten-building sample has not been assumed available or assessed.

## Evidence, reproducibility and review record

- [Final source inventory and hashes](../../sources/inventories/2026-final/counties.json); [separate Preliminary inventory](../../sources/inventories/2026-preliminary-supplemental/counties.json).
- [County summary](../../reports/2026-nal-quality/README.md), [field controls](../../reports/2026-nal-quality/field-controls.json), [all use-code counts](../../reports/2026-nal-quality/use-code-counts.json) and [run provenance](../../reports/2026-nal-quality/run.json).
- [Source scanner and inclusion logic](../../scripts/nal_quality.py), [boundary tests](../../tests/test_nal_quality.py), [saved-report checks](../../scripts/validate_quality_report.py) and [reproduction instructions](../../sources/README.md).
- [2026 DOR guide reference](../../sources/catalog.json): fields 8 (004/005/009), 47–50 and 52. Full source copies, parcel-level locators and private review material remain outside public Git.
- [Every-field wiki](../field-wiki.md); [manual gates](../manual-review.md); [RED-92](https://linear.app/redbrookinsurance/issue/RED-92/verify-condocooperative-inclusion-and-reconcile-county-controls).

Run: `nal-quality-2026-11-30T022024443758Z`. Scanner: `nal-quality-0.1.0; script_sha256=7ba95446339ea058a85282c037c7b4f02fe7ec8b489028c2a7e8f1a89ed6b188`. Audit timestamps use UTC; the local run date is 2026-11-29.

Validation evidence: 16 synthetic boundary tests pass across acquisition and row-quality logic. Scope/wiki validation and saved-report lineage/partition checks pass. This is implementation validation, not independent source verification or human approval.

**Decision:** pending. **Reviewer(s):** unassigned. **Decision time, rationale and approved Git commit:** pending. No signatures or approvals are inferred from prior instructions to begin work.

Reopen G1 for a new/revised archive, a different year/stage, an inclusion override, new structural/key exceptions, or changed coverage claims. A later DeSoto Final file must be acquired, checked and reconciled to its own new run before replacing the gap. G2–G5 remain pending.
