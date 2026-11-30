# Field wiki

Every defined business, source-inventory and shared audit field has an individual wiki. Field implementation and production approval are separate; no building has been assessed.

## Identity

| Field | Definition |
| --- | --- |
| [Assessment year](fields/assessment_year.md) | Assessment vintage of the source record. |
| [Roll stage](fields/roll_stage.md) | Certification stage of the selected source file. |
| [County name](fields/county.md) | County name without the word County. |
| [Parcel IDs](fields/parcel_ids.md) | All source parcel identifiers linked to this building. |
| [Land use code](fields/land_use_code.md) | DOR use classification used for inclusion. |
| [Original physical address](fields/raw_address.md) | Unmodified physical street, supplemental address, city and ZIP source values. |
| [Standardized street address](fields/street_address.md) | Building street address with dwelling-unit identifiers removed. |
| [City](fields/city.md) | City attached to the physical address. |
| [ZIP Code](fields/zip5.md) | Five-digit physical-address ZIP Code. |
| [Public building ID](fields/building_id.md) | Requested human-readable building identifier. |
| [Internal building key](fields/building_key.md) | Stable internal identifier supporting revisions and crosswalks. |
| [Building geometry reference](fields/building_geometry.md) | Reference to the geometry used to resolve the individual structure. |

## Building

| Field | Definition |
| --- | --- |
| [Year built](fields/year_built.md) | Actual construction year reported for the resolved building. |
| [Effective year built](fields/effective_year_built.md) | Effective age year as reported in assessment data. |
| [Unit count](fields/unit_count.md) | Distinct dwelling units assigned to the building. |
| [Total just value](fields/total_just_value.md) | Sum of attributable source just values for the building. |
| [Total living area (NAL basis)](fields/total_living_area.md) | Aggregated NAL effective living/usable area on the source basis. |
| [Average just value per unit](fields/average_just_value.md) | Total attributable just value divided by the matching dwelling-unit count. |
| [Average living area per unit](fields/average_living_area.md) | Total attributable NAL area divided by the matching dwelling-unit count. |
| [Aggregation coverage](fields/aggregation_coverage.md) | Coverage and reconciliation detail for counts, values and areas. |
| [Construction type](fields/construction_type.md) | Building-specific source construction description. |
| [AIR construction code](fields/air_construction_code.md) | Supported model construction classification, when mapping is established. |
| [Number of stories](fields/stories.md) | Number of stories for the individual building, with counting convention. |
| [Building height](fields/building_height.md) | Height under the definition required by the selected code rule. |
| [Multifamily class](fields/multifamily_class.md) | MF I, II or III classification under a named program rule. |

## Location

| Field | Definition |
| --- | --- |
| [Latitude](fields/latitude.md) | Latitude of the selected building point. |
| [Longitude](fields/longitude.md) | Longitude of the selected building point. |
| [Coordinate quality](fields/coordinate_quality.md) | Method, datum, precision and uncertainty of the selected point. |
| [Governing jurisdiction](fields/jurisdiction.md) | Authority governing permits and applicable local code requirements. |
| [Code wind exposure](fields/terrain.md) | Exposure category under the applicable wind-standard method. |
| [Carrier terrain classification](fields/carrier_terrain.md) | Terrain category under a specifically named carrier rule. |
| [Wind region](fields/wind_region.md) | Single display classification for the selected code context. |

## Wind

| Field | Definition |
| --- | --- |
| [Common wind reference](fields/reference_code.md) | Common edition for location comparison. |
| [Reference wind-speed standard](fields/wind_speed_standard.md) | Standard used for the common location wind query. |
| [Risk category](fields/risk_category.md) | Risk category used for the relevant wind calculation. |
| [Location-required wind speed (2023)](fields/wind_speed.md) | Site wind speed under the 2023 reference, with applicable Florida/local requirements. |
| [Reference wind-speed basis](fields/wind_speed_basis.md) | Measurement and design basis accompanying the speed. |
| [Documented building design speed](fields/documented_design_speed.md) | Speed expressly recorded in building-specific design evidence. |
| [Documented design standard](fields/design_speed_standard.md) | Standard edition supporting the documented design speed. |
| [Documented design-speed basis](fields/design_speed_basis.md) | Ultimate/nominal and gust/fastest-mile basis from the design record. |

## Code

| Field | Definition |
| --- | --- |
| [Applicable permit date](fields/permit_date.md) | Date relevant to selecting a governing construction or alteration rule. |
| [Permit-era code](fields/permit_era_code.md) | Applicable code edition for the relevant construction or alteration scope. |
| [ASCE opening-protection statement](fields/asce_opening_protection_statement.md) | Exact relevant wording and conditions in the saved hazard report. |
| [Opening protection required (2023 reference)](fields/opening_protection_required_2023.md) | Code requirement for the reference scenario and specified component scope. |
| [Opening protection required (applicable era)](fields/opening_protection_required_permit_era.md) | Requirement under the code actually applicable to that building/scope. |

## Mitigation

| Field | Definition |
| --- | --- |
| [Assumed opening protection](fields/assumed_opening_protection.md) | Code-floor scenario assumption derived from the applicable opening requirement. |
| [Verified installed opening protection](fields/opening_protection.md) | Building-specific evidence of installed opening protection. |
| [Carrier-allowed opening credit](fields/opening_protection_credit.md) | Credit allowed by an applicable carrier rule and evidence requirements. |
| [Roof cover](fields/roof_cover.md) | Roof-cover material/system, age, installation/replacement scope and applicable code classification. |
| [Roof deck attachment](fields/roof_deck_attachment.md) | Deck fastening schedule/system for the relevant roof, including spacing and fastener details when supported. |
| [Secondary water resistance](fields/secondary_water_resistance.md) | Secondary barrier system and extent, with precise definition and evidence. |
| [Roof shape](fields/roof_shape.md) | Shape of the resolved building roof, with any required geometric proportions. |
| [Roof-to-wall attachment](fields/roof_to_wall_attachment.md) | Connection system, scope and weakest-link convention where the approved rule requires one. |
| [Rating fallback](fields/rating_fallback.md) | Separate input used only if a downstream rating system requires a value. |

## Audit

| Field | Definition |
| --- | --- |
| [Record key](fields/record_key.md) | Stable identifier for an evidence, review or observation record. |
| [Subject key](fields/subject_key.md) | Building, parcel or source-file entity to which a record applies. |
| [Field ID](fields/field_id.md) | Dictionary field described by an observation. |
| [Value context](fields/context.md) | Distinguishes observation, common reference and code-floor scenario. |
| [Value](fields/value.md) | Typed content conforming to the referenced dictionary field. |
| [Evidence status](fields/evidence_status.md) | How the substantive value is supported. |
| [Derivation type](fields/derivation_type.md) | Mechanism producing a value. |
| [Source IDs](fields/source_ids.md) | Reference catalog and acquired assets supporting the value. |
| [Source locator](fields/source_locator.md) | Exact source column, row, feature, page or section. |
| [Source URI](fields/source_uri.md) | Retrievable location of the source asset. |
| [Source version](fields/source_version.md) | Vintage, submission or edition identity. |
| [Source checksum](fields/source_sha256.md) | SHA-256 fingerprint of the exact input asset. |
| [Retrieval time](fields/retrieved_at.md) | UTC time the evidence was acquired. |
| [Applicable date](fields/effective_at.md) | Date or interval to which evidence or a rule applies. |
| [Rule version](fields/rule_version.md) | Version of normalization, spatial, aggregation or code method. |
| [Input record keys](fields/input_record_keys.md) | Dependencies used in a derived value. |
| [Review status](fields/review_status.md) | Disposition of a required human review. |
| [Reviewer](fields/reviewer.md) | Accountable person making a recorded review decision. |
| [Review time](fields/reviewed_at.md) | UTC time of an actual decision. |
| [Decision reason](fields/decision_reason.md) | Reason for a derivation, exception or review disposition. |
| [Run ID](fields/run_id.md) | Identifier for a reproducible processing run. |

## Source Inventory

| Field | Definition |
| --- | --- |
| [DOR county code](fields/county_code.md) | Two-digit DOR county number, distinct from FIPS. |
| [Source availability](fields/source_availability.md) | Availability of a county/year/Final candidate in the checked publisher listing. |
| [Candidate count](fields/candidate_count.md) | Number of publisher-listed files matching the county and requested Final vintage. |
| [Source file name](fields/source_file_name.md) | Publisher-listed archive name. |
| [Source file bytes](fields/source_file_bytes.md) | Publisher-listed archive length in bytes. |
| [Publisher modification time](fields/source_modified_at.md) | Modification time reported by the directory. |
| [Acquisition status](fields/acquisition_status.md) | Outcome of downloading and checking the selected source archive. |
| [Source validation summary](fields/validation_summary.md) | Specific checks completed and their limits, or an acquisition error. |
