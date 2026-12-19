# Incremental ETL Engineering Readiness

**Project:** PharmacyOS\
**Status:** ENGINEERING VALIDATION PASSED — DEPLOYMENT NOT APPROVED\
**Validation Environment:** Isolated PostgreSQL 17 test cluster\
**Test Database:** pharmacyos_incremental_etl_test\
**Test Host:** 127.0.0.1\
**Test Port:** 55432\

---

## 1. Executive Summary

The PharmacyOS incremental ETL control framework has completed
its isolated engineering validation.

The implementation includes batch management, watermark
management, change detection, checkpoint management, audit
logging, database-level integrity controls, concurrency
protection, and runtime privilege restrictions.

The database migration was applied, tested, rolled back,
and reapplied successfully in an isolated PostgreSQL
environment.

No production database migration was performed.

The existing PharmacyOS source tables, source data, and
production ETL workflows were not modified during this
validation.

## 2. Validated Components

| Component | Validation Result |
|---|---|
| Batch management | PASS |
| Watermark management | PASS |
| Change detection | PASS |
| Checkpoint management | PASS |
| Audit logging | PASS |
| Database migration syntax | PASS |
| Migration application | PASS |
| Migration rollback | PASS |
| Migration reapplication | PASS |
| Composite foreign-key validation | PASS |
| Batch state protection | PASS |
| Watermark advancement controls | PASS |
| Failed-batch watermark protection | PASS |
| Optimistic concurrency protection | PASS |
| Two-session concurrency behavior | PASS |
| Runtime role privilege restrictions | PASS |

## 3. Python Validation

The incremental ETL control test suite completed with:

- 28 tests passed.
- No reported test failures.

The Python control modules remain separate from the
production ETL execution path.

The current implementations of the batch, watermark,
checkpoint, change detection, and audit controls are
engineering prototypes and are not yet fully integrated
with persistent database operations.

## 4. Database Migration Validation

The draft V2 migration was validated against the isolated
PostgreSQL test database.

Validated database objects:

| Object | Count |
|---|---:|
| Control tables | 5 |
| Foreign keys | 5 |
| Indexes | 14 |
| Functions | 2 |
| Triggers | 1 |

The migration was successfully:

1. Applied to a clean isolated test database.
2. Validated through database behavior tests.
3. Rolled back.
4. Reapplied successfully.

The rollback removed the control schema and its associated
objects from the isolated test database.

The migration remains a draft and has not been applied
to the production PharmacyOS database.

## 5. Concurrency Validation

The two-session concurrency test verified that:

- Session A successfully inserted and committed a RUNNING
  FDA batch.
- Session B attempted to insert another RUNNING FDA batch.
- PostgreSQL rejected Session B through the
  `uq_etl_batches_one_running_per_source` unique index.

The database behavior was confirmed by PostgreSQL output.

PowerShell did not reliably expose the process exit codes
through the original Start-Process test script. Therefore,
the process exit-code assertions are not considered
validated.

The test fixtures were subsequently checked and confirmed
absent from the test database.

## 6. Runtime Security Validation

A dedicated runtime role was created:

`pharmacyos_etl_runtime`

Role configuration:

- NOLOGIN
- NOSUPERUSER
- NOCREATEDB
- NOCREATEROLE
- NOREPLICATION

Validated permissions:

| Permission | Result |
|---|---|
| Schema USAGE | ALLOWED |
| Batch INSERT | ALLOWED |
| Batch UPDATE | ALLOWED |
| Direct watermark UPDATE | DENIED |
| Batch DELETE | DENIED |
| Watermark function EXECUTE | ALLOWED |

The role successfully passed the explicit non-superuser
and direct-update denial tests.

PUBLIC access to the control schema, tables, and functions
was revoked in the isolated test environment.

### Security limitation

The isolated test migration owner,
`pharmacyos_test_admin`, is a PostgreSQL superuser.

The runtime role permission tests therefore validate the
runtime privilege boundary, but do not establish the
correct production ownership model for SECURITY DEFINER
functions.

Production deployment must use a controlled,
non-superuser migration/function owner and must separately
validate function ownership, execution privileges,
search_path configuration, and role membership.

## 7. Source Integration Scope

The initial incremental ETL implementation scope is:

- FDA
- DailyMed
- NPPES

Important extraction limitations:

- FDA source acquisition still reads full source snapshots.
- NPPES source acquisition still reads full source snapshots.
- Record-level change detection can reduce unnecessary
  downstream processing.
- DailyMed archive processing can use member-level
  manifest comparison to identify changed or new members.

These capabilities must not be described as fully
incremental source extraction until source acquisition
itself uses reliable incremental mechanisms.

RxNorm and RxClass remain outside the initial incremental
source extraction scope.

## 8. Production Deployment Preconditions

The following items must be completed before production
deployment:

1. Approve the production migration plan.
2. Define a non-superuser migration owner.
3. Define and approve the production runtime role.
4. Validate SECURITY DEFINER function ownership.
5. Validate production role memberships and grants.
6. Configure production connection credentials securely.
7. Implement persistent database integration in Python.
8. Integrate batch and watermark controls with source ETL.
9. Add operational recovery and retry procedures.
10. Validate the migration against a production-like
    database backup.
11. Obtain explicit production deployment approval.

No production migration or schema modification is
authorized by this engineering validation report.

## 9. Existing Data Quality Architecture

The incremental ETL framework complements the existing
PharmacyOS data quality architecture.

Responsibility boundaries:

| Technology | Responsibility |
|---|---|
| PostgreSQL | Structural integrity and database constraints |
| Soda | Source-level data contracts and monitoring |
| dbt | Transformation-level tests |
| Great Expectations | Expectation-based batch and cross-source validation |
| pytest | Python control logic and application behavior |
| Airflow | Workflow orchestration and scheduling |

Existing Soda checks and data quality contracts must be
preserved.

## 10. Final Engineering Decision

**Decision: PASS WITH DEPLOYMENT LIMITATIONS**

The isolated engineering validation demonstrates that
the draft incremental ETL control architecture behaves
as designed across the tested database integrity,
concurrency, rollback, watermark, and runtime permission
scenarios.

The framework is ready for the next controlled
implementation phase.

It is not yet production-deployment-ready because
persistent Python integration, production ownership,
credential configuration, operational recovery, and
production migration approval remain outstanding.

---

## 11. Evidence and Artifact Inventory

### Design artifacts

- `INCREMENTAL_ETL_ARCHITECTURE_v2.md`
- `CONTROL_TABLE_SPECIFICATION_v1.md`
- `CONTROL_TABLE_SPECIFICATION_v2.md`
- `DATABASE_MIGRATION_PLAN_v1.md`
- `DATABASE_MIGRATION_PLAN_v2.md`

### Draft migration artifacts

- `DRAFT_ONLY_NOT_APPLIED__V001__create_etl_control_schema.sql`
- `DRAFT_ONLY_NOT_APPLIED__U001__drop_etl_control_schema.sql`
- `DRAFT_ONLY_NOT_APPLIED__V001_REV2__create_etl_control_schema.sql`
- `DRAFT_ONLY_NOT_APPLIED__U001_REV2__drop_etl_control_schema.sql`

### Validation artifacts

- `implementation/testing/python/test_incremental_etl_controls.py`
- `E:\PharmacyOS_Test_Environment\incremental_etl_v2\tests\validate_etl_control_v2.sql`
- `E:\PharmacyOS_Test_Environment\incremental_etl_v2\security\inspect_security_permissions.sql`
- `E:\PharmacyOS_Test_Environment\incremental_etl_v2\security\configure_and_test_runtime_role.sql`

### Environment boundary

All database validation described in this report was
performed against the isolated test database:

`pharmacyos_incremental_etl_test`

Production database:

`pharmacyos`

Production schema changes: NOT PERFORMED.

Production data modifications: NOT PERFORMED.

---

**PharmacyOS — Incremental ETL Engineering Readiness**\
**Final validation report**
