# Decision register

## Established scope

| Decision | Record |
| --- | --- |
| Initial assessment vintage | **2025 Final**, selected by Conor on 2026-11-29. Keep configurable for later years. |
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

1. **Source inventory gate:** select one authoritative 2025 Final revision per county; identify public gaps and the approved external data/evidence storage destination. No preliminary/year substitution by default.
2. **Before scaling:** assign reviewers for GIS, code applicability and release QA; approve calibration size, error tolerances and boundary treatment based on observed sources.
3. **Before carrier modeling:** confirm Citizens HO-6-only mapping versus additional programs, the current rules and MF class definitions. Statewide data ingestion does not wait for this later rating decision.

No more decisions are required to commit this scope package. Pipeline implementation and data acquisition are the next work stage; no source files or building assessments are claimed complete.
