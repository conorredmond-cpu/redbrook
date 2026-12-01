# Decision register

## Established scope

| Decision | Record |
| --- | --- |
| Initial assessment vintage | **2026 Final**, selected by Conor on 2026-11-29, superseding the earlier 2025 Final choice that day. Keep configurable for later years. |
| Population | All publicly available Florida condos and cooperatives, using all counties' authoritative Final inputs. Investigate coding/coverage exceptions. |
| Current scenario | Code-floor base first. Keep assumptions distinct from verified observations. Likely scenario deferred. |
| Building resolution | Geometry-supported individual building aggregation; strip dwelling-unit tokens while preserving building identity; explicit collision review. |
| Public ID | COUNTY NAME - STANDARDIZED STREET ADDRESS - 5-DIGIT ZIP; no word County. |
| Wind reference | FBC 2023 with retained permit-era code, standard edition, risk category and speed basis. |
| Wind Region | One field: HVHZ, WBDR, None; add Unknown for insufficient evidence. HVHZ takes display precedence. |
| Opening-protection information | Capture ASCE report statement and conditions; derive scoped requirements and a labeled assumed field. Installed condition and carrier credit remain separate. |
| Documentation | Every field has a wiki and every populated building value has source/status lineage. |
| Git destination | `condo-building-data/` folder inside the existing public `conorredmond-cpu/redbrook` corporate repository, confirmed by Conor on 2026-11-29. Shared parent Git history; no personal standalone repository created. |

## Proposed implementation choices

These are documented design defaults, not completed human gate approvals: stable internal building keys; a many-to-many parcel-building bridge; averages per matching dwelling unit; separate observed/reference/base records; five manual gates; code exposure B/C/D separated from carrier terrain. The A/B/C terrain shorthand is not used as a code-standard classification.

## Decisions needed during implementation

1. **Source inventory gate:** select one authoritative 2026 Final revision per county; identify public gaps and the approved external data/evidence storage destination. No preliminary/year substitution by default.
2. **Before scaling:** assign reviewers for GIS, code applicability and release QA; approve calibration size, error tolerances and boundary treatment based on observed sources.
3. **Before carrier modeling:** confirm Citizens HO-6-only mapping versus additional programs, the current rules and MF class definitions. Statewide data ingestion does not wait for this later rating decision.

No more decisions are required to commit this scope package. Source acquisition and full-row validation are complete; annual parcel import awaits the concrete G1 coverage/inclusion decision. Building assessment remains pending.

## 2026-11-29: assessment-year change

The live directory exposes 2026F/2026P. Conor explicitly chose 2026 Final. The prepared 2025 request was never submitted and is retired. FBC 2023 remains the common wind reference. The 2026 Final inventory identifies 66 listed counties and a DeSoto gap; source publication dates are not asserted to be certification dates.

## 2026-11-29: DeSoto source-stage distinction

Conor identified DeSoto in the 2026P directory. The Preliminary archive is acquired as separate supplemental evidence; it is not a selected Final source. No external request has been submitted or authorized. Source inventory and acquisition are complete for the 66 selected Final archives, while G1 remains pending.

## 2026-11-29: G1 proposal ready, not approved

[Full-row controls and the proposed coverage/inclusion decision](reviews/g1-2026-source-population.md) are ready. Proposed next scope: 66 Final counties, 004/005 candidates retained despite missing features, 009 separate, and DeSoto Preliminary excluded from Final. Source coding completeness remains an explicit limitation. No project-owner signoff has been recorded.

## 2026-11-30: imagery, MF class and future unit/owner records

Conor added imagery and matched unit listings to support research on construction, roof shape/slope and stories; MF I/II/III mapping must follow supported building inputs and a named rule. Unit-numbering conventions will be established per building/tower/wing, preserving original identifiers. A unit/owner database is a later deliverable. [Evidence rules and field specifications](imagery-unit-enrichment.md) retain estimates separately from facts and the code-floor base. This scope expansion is not G1 approval.

## 2026-12-01: ground-level use for future flood analysis

Conor requested identification of a lobby or parking garage on the first level. Add ground/lowest above-grade level use and enclosure, plus the lowest residential physical ordinal. Preserve mixed use and unknowns and reconcile with building-specific unit numbering. [Field definitions and evidence rules](imagery-unit-enrichment.md#ground-level-use-and-lowest-residential-level). This scope change does not approve G1 or start flood rating.
