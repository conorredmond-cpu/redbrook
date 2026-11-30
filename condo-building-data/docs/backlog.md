# Linear-ready backlog

No Linear project or issues have been created for this request. These local planning keys are not Linear issue identifiers. Each task inherits the field-wiki and provenance definition of done.

| Key | Task | Depends on | Acceptance | Gate |
| --- | --- | --- | --- | --- |
| S01 | Inventory 2025 Final NAL for all 67 counties | None | Selected Final revisions or explicit gaps; year/stage evidence and public coverage limitations recorded. | G1 |
| S02 | Acquire selected files and register evidence | S01 | External files hashed; versions and source locators retained; no raw property data in Git. | G1 |
| S03 | Verify condo/cooperative inclusion and reconcile county controls | S02 | 004/005 tested, 009 relationship treatment explicit, coding gaps reviewed; G1 approved. | G1 |
| S04 | Implement annual parcel import and deduplication | S03 | Year/stage constraints and row accounting pass; source rows and duplicate/revision dispositions preserved. | G1 |
| S05 | Implement address normalization and requested ID candidates | S04 | Unit tokens removed across both lines; raw strings/ZIPs retained; ambiguous building tokens and collisions queued. | G2 |
| S06 | Resolve building geometry and parcel-building relationships | S05 | Calibration covers overlapping condo polygons and multi-building parcels; no assumed one-parcel-one-building rule. | G2 |
| S07 | Build and reconcile requested building aggregates | S06 | Units/value/area conserved; averages use matched populations; conflicts/missingness disclosed; G2 approved. | G2 |
| S08 | Establish coordinates, quality and jurisdiction | S06 | Points linked to geometry; uncertain geocodes/boundaries reviewed; datum and source dates retained. | G3 |
| S09 | Define exposure, Wind Region and wind-reference workflow | S08 | Exposure method and region priority approved; edition/risk/standard/speed basis separate; local requirements addressed. | G3 |
| S10 | Capture wind reports and opening statements | S09 | Saved evidence includes inputs, report dates, scoped statements/conditions; G3 approved. | G3 |
| S11 | Collect permit-era and alteration evidence | S07, S08 | Construction/alteration scopes and applicable dates distinguished; effective-year shortcuts prohibited. | G4 |
| S12 | Approve feature and opening-protection rule tables | S10, S11 | Cited decision tables for all 12 fields; unresolved cases return unknown; code reviewer signs G4. | G4 |
| S13 | Build observed and base code-floor tables | S12 | Requirements, assumptions, installed protection and carrier credits separated; every value has lineage and wiki. | G4 |
| S14 | Complete independent QA and reproducible release | S07, S13 | Stratified checks, coverage, reconciliation, hashes, approved gates and limitations recorded; G5 signed. | G5 |

Suggested project: **Florida Condo & Cooperative Building Data — 2025 Final**. Milestones: source foundation, building master, wind reference, code-floor base, audited release. Import only after the project is created in the Redbrook Insurance workspace; attach each task to its field wikis, source evidence and Git change. No estimates or assigned reviewers are invented here.
