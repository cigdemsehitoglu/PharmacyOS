# PharmacyOS — Stage 3 Airflow Orchestration

## Status

Implementation scaffold prepared.

Airflow runtime execution is intentionally pending Docker/WSL
readiness. No Scheduler, Worker, DAG run, or container deployment
is performed by the Windows preparation workflow.

## Scope

The DAG orchestrates the existing PharmacyOS quality and
transformation workflow:

1. Runtime configuration preflight
2. Soda source-quality scan
3. Great Expectations source-quality validation
4. dbt staging build and tests
5. dbt intermediate build and tests
6. Great Expectations intermediate batch validation
7. dbt core build and tests
8. dbt marts build and tests

Soda and Great Expectations source tasks run in parallel.
Both must succeed before dbt staging begins.

The dbt layers run sequentially. Each dbt command is expected to
use `dbt build`, which executes applicable model and test steps
for the selected layer.

## Source ingestion boundary

The current DAG orchestrates quality validation and transformation
of source data already available in PostgreSQL.

It does not claim to download or ingest FDA, DailyMed, RxNorm,
RxClass, or NPPES source releases. Source acquisition tasks must
be added only after their executable scripts, release metadata,
idempotency rules, and recovery behavior are formally verified.

## Runtime configuration

The DAG obtains its project root and external commands from
environment variables.

See:

`config/stage3_runtime.env.example`

Required commands:

- `PHARMACYOS_SODA_CONTRACTS_COMMAND`
- `PHARMACYOS_GX_SOURCE_COMMAND`
- `PHARMACYOS_DBT_STAGING_COMMAND`
- `PHARMACYOS_DBT_INTERMEDIATE_COMMAND`
- `PHARMACYOS_GX_BATCH_COMMAND`
- `PHARMACYOS_DBT_CORE_COMMAND`
- `PHARMACYOS_DBT_MARTS_COMMAND`

All command values must be validated in the Linux runtime.
The DAG uses `subprocess.run` with `shell=False`.

## Dependency order

Soda and GX source-quality tasks are independent.

Both must complete successfully before staging.

The intermediate batch validation runs after intermediate
models have been built and tested.

Core and marts run only after the preceding validation succeeds.

## Retry policy

Default task policy:

- Retries: 2
- Initial retry delay: 5 minutes
- Exponential backoff: enabled
- Maximum retry delay: 30 minutes
- Maximum concurrent DAG runs: 1

A failed upstream task prevents downstream execution under
the default Airflow dependency behavior.

## Logging

Airflow task logs capture:

- Task start and completion
- Command environment key
- Executable name
- External command standard output and standard error
- Failure exit code

Connection strings, passwords, and webhook URLs are not
intentionally written to application logs.

## Alerts

A failure callback logs the DAG, task, and run identifiers.

An optional webhook can be configured through
`PHARMACYOS_ALERT_WEBHOOK_URL`.

Webhook delivery is not considered operationally verified until
the selected notification endpoint has been tested in the
Docker/WSL runtime.

## Database safety

Database credentials must be provided using an approved
Airflow Connection or runtime secret mechanism.

Read-only quality tasks must preserve the project's
read-only database access policy.

Any future source ingestion or schema migration task must have
separate ownership, permissions, and approval.

## Windows preparation tests

The static test suite does not import Airflow and does not
require an installed Scheduler.

It checks DAG syntax and key orchestration contracts using
Python's standard library.

Run:

`python implementation/orchestration/airflow/tests/test_dag_contract.py`

Passing static tests do not constitute a successful Airflow
DAG parse, scheduler test, or runtime deployment.

## Docker/WSL deployment gate

Before runtime deployment:

1. Verify Docker Desktop and WSL integration.
2. Select and document the Airflow image/version.
3. Mount the PharmacyOS project into the runtime.
4. Provision Linux-compatible Soda, GX, and dbt environments.
5. Configure the PostgreSQL Airflow Connection.
6. Configure DBT_PROFILES_DIR and runtime secrets.
7. Populate and validate all command environment variables.
8. Validate DAG parsing.
9. Run a controlled task-level test.
10. Run a controlled DAG test against the approved database.
11. Verify task retries, logs, and notification delivery.

No Windows virtual environment should be reused as a Linux
container environment.

## Current limitations

- Airflow runtime has not been started.
- Docker/WSL readiness is pending.
- Runtime commands have not yet been populated.
- Source acquisition DAG tasks are not implemented.
- Webhook delivery has not been verified.
- Runtime scheduling cadence remains manual pending approval.


## Soda v4 contract runner

The Soda integration uses the installed Soda v4 CLI.

The persistent runner is:

`implementation/orchestration/airflow/scripts/run_soda_contracts.py`

The runner verifies all seven existing Soda contracts individually
using the local command:

`soda contract verify -ds DATA_SOURCE_CONFIG -c CONTRACT_FILE`

The runner continues after a non-zero contract result so the complete
source-quality inventory can be collected.

It produces individual logs and consolidated CSV, JSON, and Markdown
reports. Any non-zero contract result causes the overall runner to
return a non-zero exit code, preventing downstream pipeline promotion.

The data-source configuration must preserve the read-only transaction
option. Database credentials are supplied through runtime environment
variables and are not stored in the runner source.

The runner has standard-library unit tests and does not import Airflow.


## Great Expectations integration

The GX source-quality task invokes:

`implementation/orchestration/airflow/scripts/run_gx_source_quality.py`

The source runner executes the existing PostgreSQL-backed
source-quality script and requires a newly generated source-result
CSV. It then supplies the current DataFrame to the five existing
source-result Checkpoints.

The current source status policy preserves REVIEW as a separate
state. REVIEW does not automatically block the pipeline. FAIL
and unrecognized statuses do block the pipeline.

The GX batch task invokes:

`implementation/orchestration/airflow/scripts/run_gx_batch_checkpoints.py`

This wrapper runs the three PostgreSQL batch Checkpoints:

- RXNORM package match
- DailyMed label-product match
- RxClass membership

It verifies the consolidated report and read-only evidence.

The two GX tasks are separate Airflow tasks:

- Source quality runs before dbt staging.
- PostgreSQL batch quality runs after dbt intermediate and before dbt core.

The GX runner unit tests are stored in:

`implementation/orchestration/airflow/tests/test_gx_runners.py`

The local isolated GX Python environment must not be copied into
a Linux runtime. Provision a Linux-compatible GX environment and
set PHARMACYOS_GX_PYTHON for the eventual deployment.
