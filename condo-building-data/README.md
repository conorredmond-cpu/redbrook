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

Full-row source checks are complete: **11,092,084 Final records** reconcile to **1,663,402 condo/cooperative candidates**, 9,428,682 other-use records and zero structural/key quarantines. No duplicate parcel keys were found. DeSoto Preliminary separately contains 605 candidates. Missing attributes remain visible; no buildings have been assessed and no production gate is approved. [G1 review packet](docs/reviews/g1-2026-source-population.md) · [Quality controls](reports/2026-nal-quality/README.md).

[Linear project P-RED-5](https://linear.app/redbrookinsurance/project/florida-condo-and-cooperative-building-data-2026-final-5d21e7a8aacf) contains six milestones, 18 implementation/research tasks (including later unit/ownership work) and a separate DeSoto Final follow-up. Source inventory/acquisition and the all-row scan are complete; RED-92 is in review pending the explicit G1 coverage/inclusion decision.

The scope includes all publicly available condominium and cooperative records, including low-, mid- and high-rise buildings. It retains the original 12 mitigation fields. A later likely scenario, commercial-carrier expansion and executable insurance rating are outside the first release.

Validate the documentation contract from this folder:

```text
python scripts/validate_scope.py
```

This validates the scope package; it does not validate property data or approve code interpretations.

## Added research scope

[Building imagery, MF class and unit records](docs/imagery-unit-enrichment.md) defines dated evidence packs, photo/listing candidates, roof slope, supported MF mapping, building-specific unit-floor rules and a later private unit/ownership register. The scope is recorded; no new property evidence has yet been collected.
