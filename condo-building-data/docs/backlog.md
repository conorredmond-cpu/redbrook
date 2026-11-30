# Linear implementation backlog

[Open the project](https://linear.app/redbrookinsurance/project/florida-condo-and-cooperative-building-data-2026-final-5d21e7a8aacf). Updated 2026-11-29 (America/Chicago). Six milestones, 14 planned implementation tasks and a DeSoto Final follow-up. Linear tracks live execution; Git preserves scope and crosswalks.

S01 and S02 are complete for the selected 66 Final archives. The DeSoto Preliminary archive is separately retained; S15 tracks the Final-stage gap. S03 full-row validation is complete and in review; see the [G1 decision packet](reviews/g1-2026-source-population.md). All production gates remain pending.

| Scope key | Linear issue | Task | Depends on | Acceptance | Gate |
| --- | --- | --- | --- | --- | --- |
| S01 | [RED-90](https://linear.app/redbrookinsurance/issue/RED-90/inventory-2026-final-nal-for-all-67-counties) | Inventory 2026 Final NAL for all 67 counties | None | Selected Final revisions or explicit gaps; year/stage evidence and public coverage limitations recorded. | G1 |
| S02 | [RED-91](https://linear.app/redbrookinsurance/issue/RED-91/acquire-selected-files-and-register-evidence) | Acquire selected files and register evidence | RED-90 | External files hashed; versions and source locators retained; no raw property data in Git. | G1 |
| S03 | [RED-92](https://linear.app/redbrookinsurance/issue/RED-92/verify-condocooperative-inclusion-and-reconcile-county-controls) | Verify condo/cooperative inclusion and reconcile county controls | RED-91, RED-104 | 004/005 tested, 009 relationship treatment explicit, coding gaps reviewed; G1 approved. | G1 |
| S04 | [RED-93](https://linear.app/redbrookinsurance/issue/RED-93/implement-annual-parcel-import-and-deduplication) | Implement annual parcel import and deduplication | RED-92 | Year/stage constraints and row accounting pass; source rows and duplicate/revision dispositions preserved. | G1 |
| S05 | [RED-94](https://linear.app/redbrookinsurance/issue/RED-94/implement-address-normalization-and-requested-id-candidates) | Implement address normalization and requested ID candidates | RED-93 | Unit tokens removed across both lines; raw strings/ZIPs retained; ambiguous building tokens and collisions queued. | G2 |
| S06 | [RED-95](https://linear.app/redbrookinsurance/issue/RED-95/resolve-building-geometry-and-parcel-building-relationships) | Resolve building geometry and parcel-building relationships | RED-94 | Calibration covers overlapping condo polygons and multi-building parcels; no assumed one-parcel-one-building rule. | G2 |
| S07 | [RED-96](https://linear.app/redbrookinsurance/issue/RED-96/build-and-reconcile-requested-building-aggregates) | Build and reconcile requested building aggregates | RED-95 | Units/value/area conserved; averages use matched populations; conflicts/missingness disclosed; G2 approved. | G2 |
| S08 | [RED-97](https://linear.app/redbrookinsurance/issue/RED-97/establish-coordinates-quality-and-jurisdiction) | Establish coordinates, quality and jurisdiction | RED-95 | Points linked to geometry; uncertain geocodes/boundaries reviewed; datum and source dates retained. | G3 |
| S09 | [RED-98](https://linear.app/redbrookinsurance/issue/RED-98/define-exposure-wind-region-and-wind-reference-workflow) | Define exposure, Wind Region and wind-reference workflow | RED-97 | Exposure method and region priority approved; edition/risk/standard/speed basis separate; local requirements addressed. | G3 |
| S10 | [RED-99](https://linear.app/redbrookinsurance/issue/RED-99/capture-wind-reports-and-opening-statements) | Capture wind reports and opening statements | RED-98 | Saved evidence includes inputs, report dates, scoped statements/conditions; G3 approved. | G3 |
| S11 | [RED-100](https://linear.app/redbrookinsurance/issue/RED-100/collect-permit-era-and-alteration-evidence) | Collect permit-era and alteration evidence | RED-96, RED-97 | Construction/alteration scopes and applicable dates distinguished; effective-year shortcuts prohibited. | G4 |
| S12 | [RED-101](https://linear.app/redbrookinsurance/issue/RED-101/approve-feature-and-opening-protection-rule-tables) | Approve feature and opening-protection rule tables | RED-99, RED-100 | Cited decision tables for all 12 fields; unresolved cases return unknown; code reviewer signs G4. | G4 |
| S13 | [RED-102](https://linear.app/redbrookinsurance/issue/RED-102/build-observed-and-base-code-floor-tables) | Build observed and base code-floor tables | RED-101 | Requirements, assumptions, installed protection and carrier credits separated; every value has lineage and wiki. | G4 |
| S14 | [RED-103](https://linear.app/redbrookinsurance/issue/RED-103/complete-independent-qa-and-reproducible-release) | Complete independent QA and reproducible release | RED-96, RED-102 | Stratified checks, coverage, reconciliation, hashes, approved gates and limitations recorded; G5 signed. | G5 |
| S15 | [RED-104](https://linear.app/redbrookinsurance/issue/RED-104/track-desoto-preliminary-until-its-2026-final-nal-is-available) | Track DeSoto Preliminary until its 2026 Final NAL is available | RED-90 | Authoritative Final replacement acquired and validated, or explicit G1 coverage/scope disposition recorded; Preliminary never silently substituted. | G1 |

## Project documents

- [Implementation scope and acceptance criteria](https://linear.app/redbrookinsurance/document/implementation-scope-and-acceptance-criteria-0b3404e55714)
- [Field wiki and manual review gates](https://linear.app/redbrookinsurance/document/field-wiki-and-manual-review-gates-414aacc67f36)
- [G1 source/population evidence and proposed decision](https://linear.app/redbrookinsurance/document/g1-review-2026-sources-and-condocooperative-population-b184a0e9fe0b)

Codex executes research and implementation. Conor is project owner; production reviewer assignments and approvals remain pending.
