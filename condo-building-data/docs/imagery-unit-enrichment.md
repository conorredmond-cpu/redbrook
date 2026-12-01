# Building imagery, MF classification and future unit records

Scope extension recorded 2026-11-30. This adds research and future data-model work; no imagery, listing, unit-floor or owner records have been assessed or collected here. G1 remains pending: this scope discussion is not approval of the prior source-coverage proposal.

## Sequence and outputs

1. Resolve the individual building and its parcels first (RED-94/95). Keep unit identifiers even when removing them from the building aggregation address. An association address, nearby tower or parcel centroid is not a sufficient image/listing match.
2. Assemble one dated evidence pack per building: roof/aerial view, useful oblique/street elevations, relevant property/permit records, and matched unit listings or floor plans. Record unavailable views explicitly. Reuse building evidence across its units; do not repeat building research for every listing.
3. Extract source claims and visible observations for construction, stories, roof shape and slope. Produce a candidate queue, reconciled building observations and unresolved conflicts. Prefer approved plans, building records and inspections for hidden structural features; use listings for leads and source-reported claims.
4. Derive the named program's MF class from supported building form, building-level unit count and stories under its approved counting convention. Store the rule version and inputs. A photo-based story guess produces only a candidate MF class.
5. Develop a building-specific unit register and floor-numbering map as the next extension. Preserve raw labels, tower/wing identity, aliases and each unit's occupied floors.
6. Later, link units to source-dated ownership records. The first building/code-floor release does not wait for complete unit ownership. Ownership work is backlog scope, not an active acquisition task.

## What each source can establish

| Attribute | Useful evidence | Rule for adoption |
| --- | --- | --- |
| Structural construction | Assessor building card, approved structural plans, inspection; listing construction descriptions | Exterior finish alone does not establish the supporting structure. Record stucco/brick as visible finish, not proof of masonry/concrete framing. Preserve mixed construction; require a supported description and versioned mapping for AIR codes. |
| Number of stories | Full elevations, plans, assessor building detail, explicit listing building-story statement | Separate building stories from a unit's floor or internal levels. Account for parking/podium, mezzanine, basement, roof structures and split levels under a declared counting basis. One obscured elevation is incomplete evidence. |
| Roof shape | Whole-roof aerial/oblique views, roof plan, inspection | Match the entire roof system and building. Preserve mixed geometry and required proportions; a marketing label is not automatically a carrier roof-shape category. |
| Roof slope | Roof plans, inspection, appropriately measured/calibrated 3D or oblique evidence | Store numeric pitch as rise per 12 horizontal units only when supported; 4 means 4:12. A casual perspective photo can support a candidate range/category, not an exact pitch. A roof appearing flat can still have drainage slope. |
| Unit floor | Recorded condo plan/unit schedule, official floor plan, matched explicit listing statement | Distinguish marketing floor label from physical ordinal. Validate the numbering rule per building/tower/wing and its exceptions; do not infer a universal hundreds/thousands-digit rule. |
| Ownership | Source-dated assessor record, deed or relevant cooperative interest record | Record the party and role actually reported. Tax-roll owner is not automatically current legal owner, resident or insured. A cooperative titleholder does not enumerate individual member interests. |

No ordinary exterior image establishes roof-deck fasteners, roof-to-wall connectors, secondary water resistance or opening impact ratings. Images can show visible features; installed mitigation and carrier eligibility retain their existing separate evidence requirements.

## Candidate estimates and evidence discipline

Keep the existing four evidence statuses: verified, explicit carrier rule, code-based assumption and unknown. Add a **research_candidate** context for estimates. A candidate record identifies its target field, source assets, image/listing locator, candidate value, method/version, qualitative confidence and rationale. The selected building value remains unknown unless supported. Image/listing inference is not a code-based assumption. No candidate automatically enters the code-floor base or activates the deferred likely scenario.

Use existing provenance fields for source URI/hash, retrieval time, subject/building linkage, rule version, review and run. Add source capture date and source subject scope; capture date can be unknown and must not be replaced with download date. An exact listing transcription verifies what that source says, not the construction claim itself. Keep copied/syndicated listings in one evidence family rather than counting them as independent corroboration. A high confidence label is not a calibrated probability or approval.

Match imagery to building outline, address, tower/wing and date. Document obstructions, partial coverage, obsolete roof views and model/rendered marketing images. Store source references and permitted evidence externally under provider terms; do not assume a bulk-download license. Each planned field has its own wiki; physical implementation must expand any nested storage structure before use.

## MF I / II / III reference and limitations

The reviewed Citizens PRM manual in filing 25-056573 defines Type I as at most 3 stories, Type II as 4-6, and Type III as 7 or more, for the 5+ unit building classification. Rule 304 directs townhouses/rowhouses to the 1-4-unit tables irrespective of unit count. Class depends on the physical building, not association-wide units or the insured unit's floor. A 1-4-unit or exception building is not forced into MF I; an unknown input is not a default class.

Locators: PDF page 52 / printed page 48, Rule 304.C.2; PDF page 50 for townhouse/rowhouse treatment. These rule pages carry edition 8/2025 within the source filing containing July 2026 tables. [Citizens' April 2025 job aid, page 7](https://training.citizensfla.com/lms/courses/core/CIS_Resources/Job_Aids/Clearinghouse_EZLynx_Premium_Mitigation_Discrepancies.pdf) corroborates the story bands. [The July 2026 update bulletin](https://www.citizensfla.com/en/-/20260430-july-2026-rate-rule-and-wind-loss-mitigation-updates) confirms the 5+ unit question and townhouse/rowhouse exception. These references do not prove that every subsequent amendment has been reviewed; approve the applicable program/edition and counting conventions before production mapping. MF class is not a structural construction code.

## Building-specific unit numbering

Keep building_key plus unit_key, unit_label_raw and unit_label_normalized. Removing a unit token from the building address must preserve it in the unit record, including leading zeros, letters and building/tower prefixes. Do not merge same-number units in different towers.

For each building/tower/wing, propose a versioned unit_floor_rule using independently supported unit-floor examples or an authoritative unit schedule. Test low, middle, high, penthouse/lettered and exception cases present in that building; compare predictions against held-out known units. Choose calibration size and error tolerance after observing the data, before scaling. Duplicate syndicated listings do not provide independent tests. Keep disagreement and unmapped units visible.

Store unit_floor_label separately from unit_floor_ordinals. Proposed physical basis: first above-grade level = 1, lower levels = -1, -2; no zero; include above-grade podium/parking levels when determining physical order. The story_count_basis and floor rule must resolve grade/level ambiguity before adopting that convention for a building. Preserve multi-level units as multiple ordinals; a marketing label can skip 13 even though physical level 13 exists. Roof-distance, height above ground and wind exposure are not implied by the unit label.

Synthetic example: a listing says unit 1204 is on marketing floor 12. It does not prove physical ordinal 12 when podium floors or skipped labels are unresolved. Preserve the reported label, leave physical ordinal unknown and review the building's plan.

## Future unit and ownership model

Use separate building, unit, party/source-owner and unit-party relationship records. One building has many units; one unit can have several reported owners over time; one party can be linked to several units. Preserve original names and source record IDs; do not merge people merely because names match. Record ownership_as_of and owner_relationship_type on each source observation, retain changes, and leave unavailable interests unknown.

Use public official records as the starting evidence, with cooperative interests and suppressed/unavailable records identified as coverage gaps. Do not promise complete owner coverage from NAL alone. Owner observations and unit-level source material stay in private external storage; the public corporate Git repository contains methods, wikis, schemas and safe summaries. Ownership research is not a contact/outreach task.

## Ground-level use and lowest residential level

Added 2026-12-01 for future flood analysis and unit-floor mapping. Capture three separate building fields: [lowest above-grade level use](fields/lowest_above_grade_level_use.md), [its enclosure](fields/lowest_above_grade_level_enclosure.md), and [lowest residential physical level](fields/lowest_residential_floor_ordinal.md). Use categories distinguish residential, lobby, parking, mixed, other, open/unoccupied and unknown; enclosure distinguishes open, partially enclosed, enclosed and unknown.

Identify the physical ground/lowest above-grade level independently of a sign or listing calling a level first floor. A ground-level garage and lobby is mixed use; retain its components and any residential use in the source scope/claim. Count above-grade parking/podium levels consistently with the unit-floor convention. Verify basements, sloping grade and split levels before assigning the lowest residential ordinal. A partial set of listings cannot establish where all residential units begin.

Use building floor-use plans, recorded unit schedules, assessor details and matched dated views. A garage entrance proves only the visible access, not exclusive use of the whole floor. An enclosed lobby can coexist with open parking; store use and enclosure separately. Review conflicts and obscured ground levels under G2, retaining candidates/unknowns where needed. RED-105 collects this evidence; RED-107 reconciles it with unit-floor rules.

Example: lobby/parking at physical level 1, parking at level 2, homes beginning at level 3. Store mixed ground-level use and lowest residential ordinal 3; a marketed first-floor unit can still occupy physical level 3.

These are descriptive layout fields for later flood analysis. They do not establish measured height above grade, elevation against a stated vertical datum, flood depth, compliant flood openings, a regulatory lowest floor, or a premium credit. Those require separate evidence and applicable model/rule review. [FEMA's elevation-certificate overview](https://www.floodsmart.gov/get-insured/elevation-certificates) explains the separate height/elevation information; no flood rating model or complete elevation schema is added here.

## Manual review and acceptance

| Gate / trigger | Review evidence | Required outcome |
| --- | --- | --- |
| G2: image/listing-to-building match, conflicting stories/materials, incomplete roof, uncertain slope | Building map/footprint, dated source views, exact claims, proposed field values and alternatives | Approve the evidence scope/method; adopt only supported observations, otherwise preserve candidate and unknown. |
| G4: MF eligibility or threshold (3/4 and 6/7), uncertain units/form, parking/podium counting | Approved program rule/version, building evidence and input lineage | Confirm rule applicability and counting basis. A derived class inherits input uncertainty; no automatic credit follows. |
| G2: unit-floor rule or exception | Unit schedule/floor plans, matched examples, held-out results, conflicts and numbering exceptions | Approve the building-specific rule or leave floor unknown; retain rule version for every mapped unit. |
| G5: later unit/owner release | Unit-party links, source dates, roles, ownership changes and public-record gaps | Review identity matches and coverage; no inference of occupancy or beneficial ownership from an owner-name string. |

The initial imagery calibration must include the MF story-band boundaries, podium/parking, multi-tower sites, mixed roof shapes, listing-only claims and missing views. All visual structural-construction candidates and all MF boundary cases need human review during calibration. Define measured error tolerances before broader application; reviewer confidence cannot turn an assumption into a verified fact. Current gate states are unchanged.
