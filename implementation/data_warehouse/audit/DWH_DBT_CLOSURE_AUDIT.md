# PharmacyOS Data Warehouse and dbt Closure Audit

- Verification date: `2026-12-17`.
- Closure decision: `PASS_WITH_LIMITATIONS`.
- Database: `pharmacyos`.
- PostgreSQL: `17.11`.
- dbt-core: `1.11.17`.
- dbt-postgres: `1.11.0`.
- Execution approach: four separate layer-scoped deployment/test runs.

## 1. Executive conclusion

The Data Warehouse and dbt implementation has been reconciled against the dbt manifest, PostgreSQL schema evidence, deployment logs, model registry, and design documentation.

The deployed architecture contains 38 analytics views. The dbt manifest contains 38 models, 242 tests, and 21 sources. All 242 tests are accounted for in successful layer-scoped runs.

The closure decision remains PASS_WITH_LIMITATIONS because eight registry entries are intentionally blocked, review-required, or planned, and design-document coverage is not complete for every deployed model.

## 2. Deployed model inventory

| Layer | Models | PostgreSQL views |
|---|---:|---:|
| Staging | 21 | 21 |
| Intermediate | 4 | 4 |
| Core | 8 | 8 |
| Marts | 5 | 5 |
| **Total** | **38** | **38** |

Machine-readable inventory: `DBT_MODEL_INVENTORY.csv`.

## 3. dbt test matrix

| Layer | not_null | unique | relationships | singular SQL | Total |
|---|---:|---:|---:|---:|---:|
| Staging | 107 | 27 | 20 | 7 | 161 |
| Intermediate | 11 | 4 | 5 | 0 | 20 |
| Core | 18 | 9 | 8 | 1 | 36 |
| Marts | 11 | 6 | 5 | 3 | 25 |
| **Total** | **147** | **46** | **38** | **11** | **242** |

The 11 singular SQL tests are attributed through their dependencies: seven staging tests, one core test, and three cross-layer Marts assertions. No test remains unresolved.

Machine-readable test artifacts: `DBT_TEST_INVENTORY.csv` and `DBT_TEST_MATRIX.csv`.

## 4. Layer-scoped execution evidence

| Layer | Deployment and test evidence | Result |
|---|---|---|
| Staging | 21 views; 161/161 tests PASS | PASS |
| Intermediate | 4 views; 20/20 tests PASS | PASS |
| Core | 8 views; 36/36 tests PASS | PASS |
| Marts | 5 views; repair successful; 25/25 tests PASS | PASS after repair |

The initial Marts deployment attempt returned code 1 and recorded two model errors. Both affected models were subsequently repaired successfully. The repair did not execute tests, migrations, or public-schema DDL. A separate Marts test run passed all 25 tests.

These are four separate layer-scoped runs. No single monolithic dbt build is claimed.

## 5. Model registry reconciliation

- Registry records: 46.
- Manifest-backed deployed models: 38.
- DEPLOYED_AND_TESTED: 30.
- DEPLOYED_VALIDATED: 8.
- Intentionally non-deployed or review records: 8.

The 21 staging and four intermediate records were synchronized to DEPLOYED_AND_TESTED after their deployment and test evidence was verified. The remaining 21 registry records were preserved.

The eight non-deployed records comprise three canonical ingredient identity blockers, two models blocked by empty operational source tables, one provider taxonomy model requiring review, and two planned Marts models awaiting grain/KPI/consumer approval.

## 6. Lineage and source dependencies

- dbt sources: 21.
- Total lineage edges: 58.
- Model-to-model edges: 37.
- Source-to-model edges: 21.

Machine-readable lineage inventory: `DBT_MODEL_LINEAGE.csv`.

## 7. Design documentation coverage

- Data Dictionary: 25 records.
- Entity Grain Matrix: 23 records.
- Source To Target Mapping: 21 records.
- Intermediate Catalog: 8 records.
- Core Catalog: 10 records.

Layer and grain contracts are present for staging/intermediate/core/marts architecture. The data dictionary, entity grain matrix, and source-to-target mapping remain design artifacts with partial coverage; they do not constitute complete per-attribute and per-model contracts for all 38 deployed views.

## 8. PostgreSQL migration state

- Migration: `001_create_analytics_schemas`.
- Result: PASS / APPLIED_STATE_CONFIRMED.
- Execution timestamp: `2026-12-17T12:05:11.499380+03:00`.
- Execution role: `postgres`.
- PostgreSQL version: `17.11`.
- Ledger: `pharmacyos_admin.schema_migrations`.
- Ledger record count: 1.
- Migration SQL SHA-256: `1445c4ea303fda74942d3c61b0b30909893dc9c72905b1715c54fa6b3612c56a`.

| Schema | Tables | Views | Materialized views |
|---|---:|---:|---:|
| public | 21 | 0 | 0 |
| staging | 0 | 21 | 0 |
| intermediate | 0 | 4 | 0 |
| core | 0 | 8 | 0 |
| marts | 0 | 5 | 0 |

The migration created pharmacyos_admin, staging, intermediate, core, and marts schemas. The applied migration is not pending and must not be rewritten.

The subsequent migration audit executed no new migration, rollback, or DDL. PostgreSQL state remained unchanged. Rollback remains unexecuted and inappropriate while deployed views occupy the analytics schemas.

Evidence: `MIGRATION_001_EXECUTION_20261217_120511_499380.md` and `POSTGRESQL_MIGRATION_STATE_AUDIT_20261217.md`.

## 9. Limitations and follow-up

1. Eight registry entries remain blocked, review-required, or planned.
2. Data dictionary, grain matrix, and source-to-target mapping coverage is partial.
3. Deployment/test execution evidence is layer-scoped; no monolithic dbt build is claimed.
4. The initial Marts deployment failed for two models; repair and the subsequent 25-test run passed.
5. Operational source tables previously confirmed empty remain outside the currently deployable operational model scope.

## 10. Closure decision

**PASS_WITH_LIMITATIONS**

The 38 deployed models, 58 lineage edges, 242 passing layer-scoped tests, reconciled model registry, and applied migration state are verified. The documented limitations remain explicit.

No new database migration or dbt deployment was executed as part of this closure audit.

## 11. Machine-readable closure artifacts

- `DBT_MODEL_INVENTORY.csv` — 38 records.
- `DBT_MODEL_LINEAGE.csv` — 58 records.
- `DBT_TEST_INVENTORY.csv` — 242 records.
- `DBT_TEST_MATRIX.csv` — 15 records.
