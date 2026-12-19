# PharmacyOS Implementation Workspace

This workspace contains the controlled implementation assets for the PharmacyOS analytical platform.

## Workstreams

- `data_warehouse/`: warehouse architecture, model catalog, metadata, audit evidence, and release reports.
- `dbt/`: SQL transformation project. Existing staging and intermediate models are preserved; core and marts are prepared as next layers.
- `migrations/`: reviewed, reversible PostgreSQL schema migrations. Migration files are not self-executing.
- `orchestration/airflow/`: Apache Airflow DAG and deployment scaffolding. The DAG is intentionally guarded and is not production-enabled.
- `quality/great_expectations/`: GX Core project structure and a design-only expectation catalog.
- `quality/soda/`: ownership notes. Existing Soda contracts remain authoritative in the existing project configuration.
- `testing/`: unit, integration, and data-quality test organization.
- `visualization/`: PostgreSQL ERD and Power BI deliverables.

## Safety status

The scaffolding generator only creates missing files. It does not overwrite existing files, connect to PostgreSQL, run dbt, execute migrations, install packages, or start Airflow/GX.

The current source schema remains `public`. No source-table DDL is included in this scaffold.
