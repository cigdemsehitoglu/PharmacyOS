# PharmacyOS Apache Airflow Workspace

## Purpose

Apache Airflow orchestrates PharmacyOS quality checks and dbt transformation
tasks. It does not replace Soda, Great Expectations, dbt tests, or pytest.

## Active DAG

The operational DAG is:

`dags/pharmacyos_pipeline_dag.py`

DAG ID: `pharmacyos_quality_and_dbt_pipeline`

The DAG uses the Airflow DAG and PythonOperator interfaces. Compatibility with
the selected Airflow version and providers must be verified before deployment.

The DAG is manually triggered, has no schedule, disables catchup, and allows
only one active run.

## Pipeline dependency flow

1. Runtime preflight.
2. Soda source quality and Great Expectations source quality in parallel.
3. dbt staging build and tests.
4. dbt intermediate build and tests.
5. Great Expectations PostgreSQL batch quality.
6. dbt core build and tests.
7. dbt marts build and tests.

Failed upstream tasks block dependent downstream tasks under the default
successful-upstream execution policy.

## Command configuration

External commands are configured through environment variables:

- `PHARMACYOS_SODA_CONTRACTS_COMMAND`
- `PHARMACYOS_GX_SOURCE_COMMAND`
- `PHARMACYOS_DBT_STAGING_COMMAND`
- `PHARMACYOS_DBT_INTERMEDIATE_COMMAND`
- `PHARMACYOS_GX_BATCH_COMMAND`
- `PHARMACYOS_DBT_CORE_COMMAND`
- `PHARMACYOS_DBT_MARTS_COMMAND`

Commands are parsed into argument lists and executed with `shell=False`.
Subprocess and Airflow task timeouts are configured in the DAG.

Credentials must be supplied through Airflow Connections or a managed secret
mechanism. Do not hard-code passwords or connection strings in DAG files.

## Deployment architecture

The intended deployment is a Linux-based Docker or WSL2 environment.

Do not install Airflow into the PharmacyOS Python 3.14 environment or the
isolated dbt, Soda, and Great Expectations environments.

Airflow metadata storage must be separate from the PharmacyOS application
PostgreSQL database. The existing PharmacyOS database remains the data source
and transformation target.

## Runtime status

The DAG and its static structure have been prepared. Airflow runtime deployment
and end-to-end pipeline execution have not yet been performed.

The Docker/WSL2 environment, Airflow version, provider compatibility, database
connectivity, and Linux command configuration must be verified before the
first runtime execution.
