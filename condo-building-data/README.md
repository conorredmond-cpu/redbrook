# Florida condominium and cooperative building data

Redbrook's scoped plan for a statewide **2026 Final NAL** building database and a **code-floor base scenario**, using traceable public-source evidence.

This project lives in `condo-building-data/` within the corporate `conorredmond-cpu/redbrook` repository. It shares the parent Git history; it is not a separate repository or submodule. The repository is public. Commit methods, documentation and source manifests; keep raw property records, private review material and credentials in approved external storage.

## Start here

- [Implementation steps and acceptance criteria](docs/implementation-plan.md)
- [Every-field wiki](docs/field-wiki.md)
- [Data model and evidence rules](docs/data-model.md)
- [Manual review gates](docs/manual-review.md)
- [Decisions and remaining setup choices](docs/decisions.md)
- [Linear implementation backlog](docs/backlog.md)
- [Sources and acquisition plan](sources/README.md)
- [Git and release workflow](docs/git-workflow.md)

## Current state

The 2026 Final source inventory is complete: 66 publisher-listed county archives have been acquired with SHA-256 hashes, byte-length checks, ZIP CRC checks, required-column checks and first-record county/year/type checks. DeSoto's Preliminary archive is retained separately as supplemental evidence. Final coverage remains **66 of 67 counties**; no preliminary substitution is included in the Final input manifest.

[Source inventory and validation limits](sources/inventories/2026-final/README.md) · [Separate DeSoto Preliminary evidence](sources/inventories/2026-preliminary-supplemental/README.md).

No all-row validation, building assessments or production gate approvals are claimed. [Linear project P-RED-5](https://linear.app/redbrookinsurance/project/florida-condo-and-cooperative-building-data-2026-final-5d21e7a8aacf) contains six milestones, 14 implementation tasks and a separate DeSoto Final follow-up. Source inventory/acquisition tasks are complete; inclusion controls and G1 review are next.

The scope includes all publicly available condominium and cooperative records, including low-, mid- and high-rise buildings. It retains the original 12 mitigation fields. A later likely scenario, commercial-carrier expansion and executable insurance rating are outside the first release.

Validate the documentation contract from this folder:

```text
python scripts/validate_scope.py
```

This validates the scope package; it does not validate property data or approve code interpretations.
