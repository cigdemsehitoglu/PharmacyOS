# PharmacyOS dbt Layer Execution and Test Report

**Verification date:** 2026-12-17
**Database:** pharmacyos
**dbt-core:** 1.11.17
**dbt-postgres:** 1.11.0
**Overall layer test status:** PASS

## Model and test inventory

| Layer | Models | Tests | Passed | Errors |
|---|---:|---:|---:|---:|
| Staging | 21 | 161 | 161 | 0 |
| Intermediate | 4 | 20 | 20 | 0 |
| Core | 8 | 36 | 36 | 0 |
| Marts | 5 | 25 | 25 | 0 |
| **Total** | **38** | **242** | **242** | **0** |

## Execution evidence

### Staging

- Models: 21
- Tests: 161/161 PASS
- WARN: 0
- ERROR: 0
- SKIP: 0
- NO-OP: 0
- Log: `implementation\data_warehouse\audit\DBT_STAGING_TESTS_20261217_123315.log`

### Intermediate

- Models: 4
- Tests: 20/20 PASS
- WARN: 0
- ERROR: 0
- SKIP: 0
- NO-OP: 0
- Log: `implementation\data_warehouse\audit\DBT_INTERMEDIATE_DEPLOYMENT_20261217_123557.log`

### Core

- Models: 8
- Tests: 36/36 PASS
- WARN: 0
- ERROR: 0
- SKIP: 0
- NO-OP: 0
- Log: `implementation\data_warehouse\audit\DBT_CORE_DEPLOYMENT_20261217_130855.log`

### Marts

- Models: 5
- Tests: 25/25 PASS
- WARN: 0
- ERROR: 0
- SKIP: 0
- NO-OP: 0
- Log: `implementation\data_warehouse\audit\MARTS_TEST_EXECUTION_20261217_141926.log`

## Test ownership

- PostgreSQL: physical integrity constraints.
- Soda: source-level contracts and monitoring.
- dbt: transformed model tests.
- Great Expectations: batch-level acceptance and distribution checks.
- pytest: Python transformation logic.

Marts includes 22 direct model tests and 3 Core-to-Marts reconciliation tests.
The three cross-layer tests are included once in the 25-test Marts total.

## Deployment inventory

- Staging: 21 views.
- Intermediate: 4 views.
- Core: 8 views.
- Marts: 5 views.
- Total: 38 analytics views.
- Public: 21 source tables and 0 views.

## Migration state

Migration 001_create_analytics_schemas was applied before this report.
Its applied state is recorded in pharmacyos_admin.schema_migrations.
No migration was executed during the documented dbt test runs.

## Qualification

The 242 tests passed in separate layer-scoped executions.
This is not evidence of one monolithic dbt build.
Airflow and Great Expectations runtime execution remain separate work items.
The broader Advanced Data Quality status remains PASS_WITH_LIMITATIONS.
