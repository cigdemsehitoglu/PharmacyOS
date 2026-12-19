# Data Layer Contracts

| Layer | Allowed work | Default materialization | Required controls |
|---|---|---|---|
| Source | Read existing source relations | Existing physical tables | PostgreSQL constraints; Soda source contracts |
| Staging | Explicit source projections and light technical standardization | View | dbt source dependencies; no business inference |
| Intermediate | Join, reconcile, classify, and preserve evidence | View initially | dbt tests; grain/cardinality checks; documented limitations |
| Core | Reusable conformed entities and bridges | View initially; table only when justified | Approved identity rules; dbt tests; provenance |
| Marts | Business-facing analytical models | View initially; table/incremental only after measurement | KPI definitions; reconciliation; consumer validation |

## Ownership boundaries

- PostgreSQL constraints: physical integrity of existing and approved target relations.
- Soda: source-level contracts and source monitoring. Preserve current Soda contracts.
- dbt tests: transformed-model keys, required fields, relationships, and model-specific invariants.
- Great Expectations: batch-level distribution, volume-drift, and cross-source validation policies that are not already owned by Soda or dbt.
- pytest: Python transformation and matching logic.
- Airflow: orchestration, scheduling, retries, dependency management, and run logging; not a replacement for validation tools.
