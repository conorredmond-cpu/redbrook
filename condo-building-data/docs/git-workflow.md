# Git and audit workflow

This project is a folder within Redbrook's corporate repository. There is no nested `.git` folder, separate repository or submodule. Use `codex/` branches and review changes as one project. Keep unrelated corporate files unchanged.

Commit queries, transformations, configuration, field wikis, source manifests, decision records and release summaries. Keep raw inputs and generated property-level tables outside the public repository; use approved evidence storage and commit only safe references/checksums. Never commit credentials, owner personal data, confidential review packets, licensed source copies or temporary signed URLs. Public review summaries can point to access-controlled packets without exposing them.

For each method change, identify affected fields, update their wikis, run the scope validator and relevant implementation checks, and record the source/rule versions. A field is complete only when its wiki, value lineage, missing-data behavior and applicable review are complete.

For each data release, record the Git commit, exact source checksums/versions, configuration, environment, output hashes, coverage/exceptions and gate decisions. A repeat run with the same approved inputs and logic must reconcile to the same output. Corrected source files or manual decisions create a new run and preserve the old audit trail.

No data-release tag exists for this scope-only package. Linear should track tasks and approvals; Git stores the versioned methods and audit references. Link each future Linear issue to the relevant wiki and change.
