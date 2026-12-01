# Field wiki

Every business, source-control, research, unit and audit field has an individual wiki. Scope additions are not completed data collection or human approval.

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
| [Roof slope](fields/roof_slope.md) | Supported roof pitch for the identified roof segment, expressed as rise per 12 horizontal units. |
| [Story-count convention](fields/story_count_basis.md) | Explicit convention used to count a building's stories. |
| [Building form](fields/building_form.md) | Supported physical form, such as apartment-style, townhouse or rowhouse. |
| [MF classification rule reference](fields/multifamily_class_rule.md) | Named program, manual/rule, version and applicability used for MF class. |
| [Lowest above-grade level use](fields/lowest_above_grade_level_use.md) | Use of the ground/lowest above-grade physical level of the individual building, independent of marketed floor numbering. |
| [Lowest above-grade level enclosure](fields/lowest_above_grade_level_enclosure.md) | Observed enclosure of the same ground/lowest above-grade physical level: open, partially enclosed, enclosed or unknown. |
| [Lowest residential physical level](fields/lowest_residential_floor_ordinal.md) | Lowest physical level containing a dwelling unit, under the same building-specific convention as unit_floor_ordinals. |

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
| [Source validation summary](fields/validation_summary.md) | Specific completed acquisition or full-row checks and their limits, or a source-scan error. |

## Source Quality

| Field | Definition |
| --- | --- |
| [Full-row scan status](fields/qa_status.md) | Whether the acquired archive was fully scanned or the scan failed. |
| [Profiled source column](fields/source_column.md) | Exact NAL column whose source values are summarized. |
| [Source-control land-use cohort](fields/source_use_code.md) | Normalized three-digit DOR use code for an aggregate source-control cohort. |
| [Source row count](fields/row_count.md) | Logical CSV data records in the stated file or profile cohort, excluding its header. |
| [Condo/cooperative candidate row count](fields/candidate_row_count.md) | Rows passing structural/key metadata checks with normalized DOR_UC 004 or 005. |
| [Other-use row count](fields/excluded_row_count.md) | Structurally valid source rows with use codes outside 004/005. |
| [Quarantined source row count](fields/quarantined_row_count.md) | Rows that cannot enter the candidate/other-use partition because of structural or key metadata problems. |
| [Condominium candidate rows](fields/condo_row_count.md) | Valid source-row candidates with normalized DOR_UC 004. |
| [Cooperative candidate rows](fields/cooperative_row_count.md) | Valid source-row candidates with normalized DOR_UC 005. |
| [Common-area source rows](fields/common_area_row_count.md) | Valid source rows with normalized DOR_UC 009. |
| [CSV width-error rows](fields/row_width_error_count.md) | Rows whose number of parsed fields differs from the source header. |
| [County-mismatch rows](fields/county_mismatch_count.md) | Rows whose CO_NO does not match the selected source county. |
| [Assessment-year mismatch rows](fields/year_mismatch_count.md) | Rows whose ASMNT_YR does not match the selected assessment year. |
| [Real-property type mismatch rows](fields/file_type_mismatch_count.md) | Rows whose FILE_T is not R. |
| [Missing parcel-ID rows](fields/missing_parcel_id_count.md) | Rows with empty or whitespace-only PARCEL_ID. |
| [Invalid land-use-code rows](fields/invalid_use_code_count.md) | Rows whose DOR_UC cannot be safely normalized to a code from 000 through 099. |
| [Submission-ID mismatch rows](fields/submission_mismatch_count.md) | Rows whose RS_ID differs from the acquired file submission observation or is missing. |
| [Repeated parcel-key groups](fields/duplicate_key_count.md) | Distinct parcel IDs repeated among structurally valid rows in one county/year source. |
| [Extra repeated-key rows](fields/duplicate_extra_row_count.md) | Occurrences beyond the first for repeated parcel keys in one county/year source. |
| [Normalized land-use-code rows](fields/normalized_use_code_count.md) | Rows whose raw DOR_UC differs from its accepted normalized three-digit string. |
| [Missing profiled values](fields/missing_value_count.md) | Blank or whitespace-only values in a specified source column and cohort. |
| [Invalid profiled values](fields/invalid_value_count.md) | Nonblank values failing the stated column validation rule. |
| [Valid profiled values](fields/valid_value_count.md) | Nonblank values passing the stated source-column validation rule. |
| [Reported zero values](fields/zero_value_count.md) | Nonblank numeric zero strings among profiled values. |
| [Valid source-value sum](fields/valid_value_sum.md) | Exact sum of valid numeric values for NO_RES_UNTS, JV or TOT_LVG_AREA in the specified cohort. |
| [Minimum valid source value](fields/valid_value_min.md) | Smallest valid numeric value in the declared profile cohort. |
| [Maximum valid source value](fields/valid_value_max.md) | Largest valid numeric value in the declared profile cohort. |
| [Private logical record locator](fields/row_number.md) | Logical CSV record number in a private exception log, with the header numbered one. |
| [Private source parcel identifier](fields/parcel_id.md) | A single source PARCEL_ID carried only in private source exception records. |
| [Private exception reason](fields/reason.md) | Machine-readable explanation for a row or field exception in external evidence storage. |

## Research

| Field | Definition |
| --- | --- |
| [Image capture or claim publication date](fields/source_capture_date.md) | Known capture/publication date of the specific image or source claim. |
| [Source subject and visible scope](fields/source_subject_scope.md) | Identified building, tower, unit, elevation or roof segment actually supported by a source. |
| [Source-reported claim](fields/source_claim.md) | Exact or faithful attributed claim from a source before adopting it as a building fact. |
| [Research candidate value](fields/candidate_value.md) | A proposed value or range for the field identified by field_id, separate from its adopted value. |
| [Candidate confidence assessment](fields/candidate_confidence.md) | Qualitative unassessed/low/medium/high assessment of candidate support under a documented method. |

## Unit

| Field | Definition |
| --- | --- |
| [Stable unit key](fields/unit_key.md) | Internal identifier for one resolved unit linked to its building_key. |
| [Original unit label](fields/unit_label_raw.md) | Unit/apartment identifier exactly as supplied by its source. |
| [Normalized unit label](fields/unit_label_normalized.md) | Search/matching representation of a unit label under a versioned normalization rule. |
| [Reported unit floor label](fields/unit_floor_label.md) | Source-reported marketed or official floor label for a unit. |
| [Physical floors occupied by unit](fields/unit_floor_ordinals.md) | Supported physical level ordinals occupied by the unit under its approved building-specific convention. |
| [Unit-numbering rule reference](fields/unit_floor_rule.md) | Versioned building/tower/wing-specific rule or explicit schedule linking unit labels to floors. |
| [Property ownership form](fields/property_tenure.md) | Supported condominium, cooperative or other ownership form of the linked record. |

## Ownership

| Field | Definition |
| --- | --- |
| [Source-reported owner name](fields/owner_name_raw.md) | Party name exactly as reported by the dated ownership source. |
| [Source-reported ownership relationship](fields/owner_relationship_type.md) | Role actually supported by the ownership source, such as assessor-reported owner, deed grantee or cooperative titleholder/member interest. |
| [Ownership observation as-of date](fields/ownership_as_of.md) | Date to which the source ownership statement applies, when known. |
