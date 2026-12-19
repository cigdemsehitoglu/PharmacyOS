# PharmacyOS — ETL Control Database Migration Plan

## 1. Objective

Create isolated ETL control objects without modifying existing business
tables, constraints, indexes, views, or source data.

Target schema:

`etl_control`

The migration is additive.

## 2. Draft Migration

Proposed version:

`V001__create_etl_control_schema.sql`

Objects:
1. etl_control schema
2. etl_batches
3. etl_watermarks
4. etl_checkpoints
5. etl_record_state
6. etl_change_log
7. Supporting indexes and constraints

The SQL draft is stored beside the design documents. It is not an
executed migration and must not be copied into the active migration
runner before formal approval.

## 3. Pre-Migration Checks

Before any database execution:

- Confirm the target database and PostgreSQL version.
- Export the current schema definition.
- Capture current public table, view, constraint, and index counts.
- Capture row counts for existing business tables.
- Confirm the etl_control schema does not already exist.
- Verify migration-user privileges.
- Verify a recoverable database backup.
- Review SQL with a second pass for foreign keys and rollback ordering.
- Test the draft against a disposable PostgreSQL database first.

## 4. Controlled Application Sequence

Stage A — Design approval:
- Review architecture.
- Review table specification.
- Review constraints and indexes.
- Review forward and rollback SQL.

Stage B — Isolated validation:
- Create a disposable database.
- Apply the migration draft.
- Inspect all object definitions.
- Test constraints and foreign keys.
- Test rollback.
- Reapply the migration to verify the migration runner behavior.

Stage C — Production authorization:
- Obtain explicit approval for the target database change.
- Confirm backup and maintenance window.
- Confirm no ETL process is running.
- Apply one versioned migration.
- Verify only the etl_control schema was added.

Stage D — Post-migration verification:
- Compare public schema objects with the pre-migration snapshot.
- Compare existing business table row counts.
- Verify all control-table constraints and indexes.
- Verify the application role's intended permissions.
- Record migration version and evidence.

## 5. Rollback Strategy

Proposed rollback:

`U001__drop_etl_control_schema.sql`

Rollback is restricted to the new control schema.

Rules:
- Do not use DROP SCHEMA ... CASCADE.
- Drop dependent control tables in reverse dependency order.
- Drop the etl_control schema only after its tables have been removed.
- Do not drop, truncate, or alter public business tables.
- Export control metadata before rollback if it contains useful run history.
- Do not rollback while a batch is running or recovery is in progress.

## 6. Compatibility

The migration must not:
- Rename or alter existing business columns.
- Change existing primary keys or foreign keys.
- Change existing Soda contracts.
- Change dbt source definitions.
- Change Great Expectations suites.
- Change Airflow DAG behavior.
- Trigger an ETL run.
- Delete or reload existing source records.

## 7. Acceptance Criteria

The migration design is ready for implementation when:

- All five proposed control tables are documented.
- All foreign-key relationships are explicit.
- Source and status constraints are defined.
- Concurrency protection is defined.
- Rollback is reversible and scoped.
- Disposable-database tests pass.
- Existing public-schema objects remain unchanged.
- Existing business data counts remain unchanged.

## 8. Current Status

DESIGN ONLY — NOT APPLIED

No PostgreSQL connection, DDL execution, migration run, ETL execution,
or business-data modification is part of this design stage.
