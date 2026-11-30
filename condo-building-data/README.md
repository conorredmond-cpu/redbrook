# Florida condominium and cooperative building data

Redbrook's scoped plan for a statewide **2025 Final NAL** building database and a **code-floor base scenario**, using traceable public-source evidence.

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

Scope, field definitions, review gates and backlog are prepared. No 2025 NAL files have been acquired by this setup, no buildings have been assessed, and no production gate is approved. [Linear project P-RED-5](https://linear.app/redbrookinsurance/project/florida-condo-and-cooperative-building-data-2025-final-5d21e7a8aacf) now contains six milestones and 14 linked implementation issues (RED-90 through RED-103). The first implementation milestone is the 67-county 2025 Final source inventory.

The scope includes all publicly available condominium and cooperative records, including low-, mid- and high-rise buildings. It retains the original 12 mitigation fields. A later likely scenario, commercial-carrier expansion and executable insurance rating are outside the first release.

Validate the documentation contract from this folder:

```text
python scripts/validate_scope.py
```

This validates the scope package; it does not validate property data or approve code interpretations.
