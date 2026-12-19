# PharmacyOS Data Quality Workspace

## Tool ownership

- PostgreSQL constraints: physical integrity.
- Soda: source-level contracts and source scans. Preserve existing contracts and their established configuration location.
- dbt tests: transformed-model keys, required fields, relationships, and model invariants.
- Great Expectations: approved batch-level volume, distribution, and cross-source validation policies not already owned by Soda or dbt.
- pytest: Python logic tests.

Do not copy or recreate the existing Soda contracts under this implementation directory. `quality/soda/` is an implementation/documentation workspace; the existing project Soda configuration remains authoritative.
