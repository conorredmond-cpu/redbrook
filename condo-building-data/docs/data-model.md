# Data model and evidence contract

## Logical records

The physical database technology remains an implementation choice after source sizing. The following logical separation is required regardless of engine:

- **Source assets and raw records:** retain original source bytes externally; record selected county/year/revision, location, checksum and acquisition metadata. Source headers keep their published definitions.
- **Parcel master:** one authoritative selected record per county-qualified parcel and year, with inclusion and duplicate/revision disposition.
- **Building registry and parcel-building bridge:** individual physical structures, stable internal keys, human-readable IDs, geometry references and explicit relationships/allocations. Membership does not imply a value allocation.
- **Value observations:** one versioned field value per subject, context and applicable scope/time. Shared provenance fields are defined in the [wiki](field-wiki.md). Keep separate observed, reference_2023 and base_code_floor records.
- **Review records:** exception evidence, affected fields/records, reviewer, disposition, date, rationale and exact rule/input versions. Keep superseded decisions.
- **Run/release records:** code commit, configuration, input hashes, environment, outputs/checksums, coverage, gate decisions and remaining limitations.

Object fields in the dictionary are logical evidence bundles, not a final physical SQL schema. Their nested storage layouts must be expanded into documented field definitions before implementation. No new output or nested field may bypass wiki coverage. Raw externally archived source columns are described by the publisher's full source guide; every column used or exposed by this project needs an explicit project mapping.

## Evidence categories

| Status | Meaning |
| --- | --- |
| verified | Supported in the stated scope by source evidence. A verified transcription from an assessor is not an inspection of installed condition. Derived totals can be verified against complete supported inputs while retaining their source limitations. |
| explicit carrier rule | Express statement of the applicable named carrier rule and effective date; eligibility conditions still need supporting evidence. |
| code-based assumption | Scenario value based on an applicable, cited, approved code rule; not a verified installed fact. |
| unknown | Missing, conflicting or insufficient evidence. Does not mean absent, zero or no protection. |

Normalization/calculation/spatial lookup is a derivation method, not an additional evidence category. A derived value must inherit the limitations of all material inputs. A reviewer can resolve evidence conflicts or approve a method, but cannot convert an assumption into a verified observation by signing it off.

## Mandatory provenance

Each substantive value, including unknown, carries a field ID, subject, context, evidence status, derivation type, source asset references and exact locators, relevant versions/dates, rule version, input record links, review status/reason and processing run. Source assets carry durable storage pointers and SHA-256 hashes. Reviewer/date are null until an actual decision; unknown values can have empty evidence references with an explicit missing-evidence reason. Audit metadata itself is recorded once, without recursive provenance requirements.

The wiki explains how a field is produced. Value-level provenance explains where this particular building's value came from. Both are required.

## Opening-protection example

The saved ASCE report contributes a statement/conditions to the **2023 reference** requirement. Code review resolves that requirement for its component scope. Separately, permit-era evidence establishes the **building's applicable** requirement, including supported later alterations.

For the base code-floor scenario: Required means assume the applicable minimum protection; Not required means no protection is assumed for this scenario, with installed condition still unknown; Conditional/Unknown remains unresolved until reviewed. The reference_2023 context may show a different assumed requirement. Neither scenario automatically proves installed protection or earns a carrier credit. A glazing requirement is not blanket evidence about every opening.

## Nulls and conflicts

Use true nulls for unknown numeric or text values; use the documented Unknown enum where the field provides it. Preserve zero only when the source actually supports zero. Retain conflicting observations and a decision trail; do not silently take the newest, largest, average or most favorable value. Separate rating fallbacks from data and code-floor assumptions.

## Research candidates and future unit/ownership records — 2026-11-30

The [imagery/unit specification](imagery-unit-enrichment.md) adds research_candidate observations. candidate_value and candidate_confidence hold visual/listing estimates while the adopted value remains unknown. Preserve the four evidence categories; a visual inference is not a code-based assumption and does not populate the base or enable likely scenarios. Source claims and capture dates are distinct from adopted facts and retrieval time.

Add a building-linked unit register and versioned unit-floor mapping, followed later by source-dated party records and unit-party relationships. Reuse record_key/subject_key and provenance for these records, preserve many owners per unit and changes over time, and retain cooperative titleholder/member-interest distinctions. Expand all physical nested layouts before implementation. No unit-floor or ownership acquisition has started.
