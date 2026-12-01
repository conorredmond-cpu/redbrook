# Manual gates and exception review

All gates are pending. Proposed reviewer roles below have not been assigned or signed off. Routine records may proceed under an approved rule; only ambiguous records and dependent fields are held. No statewide production rule is approved merely because it appears in this scope.

| Gate | Review packet | Reviewer role | Pass condition |
| --- | --- | --- | --- |
| G1 Sources and population | County inventory, Final revision evidence, checksums, inclusion query, row/unit/value controls, omissions/cooperative exceptions | Data lead + project owner | 67-county coverage accounted for; selected authoritative inputs and exclusions approved. Missing counties explicitly prevent a complete statewide label. |
| G2 Building identity and aggregation | Raw parcel rows, normalized addresses, footprint/parcel map, proposed matches/allocations, collisions and reconciliation | GIS/data reviewer | Calibration cases resolved or documented unknown; no duplicate contributions; requested ID unique for released resolved structures. |
| G3 Location and wind | Point/accuracy evidence, jurisdiction boundaries, exposure method, ASCE report/settings, region and local-rule checks | GIS reviewer + wind/code reviewer | Approved method handles uncertainty and boundary cases; no silent risk-category defaults; reference/design speed separated. |
| G4 Code-floor rules | Permit/alteration scope, exact code sections/editions, decision table, exceptions, worked examples and opening-protection treatment | Reviewer with Florida building-code expertise + project owner | Applicability and feature assumptions explicitly approved; no unsupported installed-condition or carrier-credit claims. |
| G5 Release | Reconciliation/coverage reports, exception dispositions, stratified independent checks, reproducibility and provenance/wikis | Independent QA reviewer + project owner | All required approvals recorded; critical defects corrected or withheld; limitations and unknown rates published with the release. |

## Record-level triggers

- Duplicate public ID; overlapping unit polygons; one parcel containing several buildings; unit/building tokens that cannot be separated; inconsistent city/ZIP/geometry; unresolved parcel-to-building match.
- Conflicting construction years or materials; unknown/multi-building allocation of units, value or area; impossible counts; mismatched average denominators; inconsistent source definitions.
- Parcel-centroid/address geocode uncertainty; point/footprint spanning region boundaries; incomplete jurisdiction data; exposure depending on unresolved direction/height; risk category or local wind requirements unresolved.
- Missing or contradictory permit-era applicability; later alteration affecting only part of a building; conditional opening requirements; incomplete installed protection evidence; new source/rule not covered by approved methods.

## What the reviewer sees

Use the [exception packet](templates/exception-review.md): specific question and affected building/fields; raw rows; map or relevant source excerpt; exact links/locators and versions; proposed resolution and alternatives; effects on units/values/assumptions; decision and rationale. Available outcomes: approve, correct, request more evidence, or retain unknown. Record who decided, when, and which evidence/rule version they reviewed.

Record method approvals with the [gate packet](templates/gate-review.md). A method change reopens the relevant gate and identifies records requiring rerun. No invented reviewer names, dates or signatures.

## Calibration and release sampling

Review every critical identity collision and unsupported rule application. Add a stratified sample spanning county/source types, condos/cooperatives, building heights, code eras, wind regions and missingness. Before production scaling, set sample size, error tolerances and boundary buffers from source accuracy and observed calibration errors, then record approval. Do not invent universal numeric thresholds before measuring the inputs.

## G1 packet ready for review — 2026-11-29

The [source/population packet](reviews/g1-2026-source-population.md) proposes proceeding with 66 Final counties while retaining DeSoto Preliminary separately. Full-row controls and field missingness are documented. This is a proposed limited-coverage decision; G1 remains pending.

## Imagery, MF and unit review additions — 2026-11-30

Use the [expanded evidence/acceptance table](imagery-unit-enrichment.md#manual-review-and-acceptance). G2 covers image/listing matches, roof/story/material conflicts and building-specific unit-floor rules. G4 covers MF program eligibility, boundary cases at 3/4 and 6/7 stories and counting conventions. G5 covers a later unit/owner release. Review full source evidence and alternatives; preserve candidates and unknowns when support is inadequate. No gate state changes with this scope update.

## Ground-level review additions — 2026-12-01

G2 also reviews [ground-level use, enclosure and the lowest residential level](imagery-unit-enrichment.md#ground-level-use-and-lowest-residential-level): mixed use, partial/obscured views, basements, sloping grade, split levels and conflicts between physical and marketed floor numbers. The reviewer sees floor-use plans, dated views, unit schedules and proposed ordinals. Incomplete coverage leaves candidates/unknowns; no flood credit or gate approval is implied.
