# PharmacyOS — Database Migration Plan v2

## 1. Migration Objective

Add five control tables in the isolated etl_control schema.

No existing public business table or business record may be modified.

## 2. Draft Migration

Draft:
DRAFT_ONLY_NOT_APPLIED__V001_REV2__create_etl_control_schema.sql

Rollback:
DRAFT_ONLY_NOT_APPLIED__U001_REV2__drop_etl_control_schema.sql

The migration is still a design artifact.

## 3. Changes in Revision 2

- Composite UNIQUE key on batch_id and source_name.
- Composite foreign keys on every batch-dependent control table.
- Multiple checkpoint support.
- One running batch per source.
- Terminal batch immutability trigger.
- Successful-batch validation function for watermark advancement.
- Advisory transaction lock for source/watermark concurrency.
- Expected-previous-value concurrency check.
- Public execution privileges revoked from the advancement function.

## 4. Pre-Application Requirements

Before migration execution:

1. Confirm the target database and PostgreSQL version.
2. Capture a fresh public-schema baseline.
3. Capture current business table row counts.
4. Confirm etl_control does not already exist.
5. Confirm a recoverable database backup.
6. Test the complete forward migration on a disposable database.
7. Test all composite foreign keys.
8. Test one-running-batch concurrency.
9. Test terminal batch immutability.
10. Test successful and unsuccessful watermark advancement.
11. Test transaction rollback.
12. Test rollback migration on the disposable database.

## 5. ETL Role Permissions

The actual application database role has not yet been verified.

Do not invent or hardcode a role name.

Before enabling integration:
- Identify the ETL database role.
- Grant only the table permissions it requires.
- Grant execution of advance_watermark to that role.
- Keep direct watermark INSERT and UPDATE unavailable to ordinary
  application writers.
- Verify ownership and SECURITY DEFINER behavior.

## 6. Final Application Transaction

The application must update batch success and watermark advancement
within the same PostgreSQL transaction.

A watermark must never advance independently of its successful batch.

The application validates the source-specific monotonic progression
before invoking the database function.

## 7. Rollback

Rollback is limited to the new etl_control schema.

- Drop the advancement function.
- Drop the batch trigger and trigger function.
- Drop dependent control tables in reverse dependency order.
- Drop etl_control without CASCADE.

Never drop, truncate or alter public business tables.

Export useful control history before rollback.

## 8. Acceptance Criteria

- Five control tables exist.
- Five composite batch/source foreign keys are valid.
- Batch status constraints pass.
- One running batch per source is enforced.
- Watermark success validation passes.
- Expected-value concurrency validation passes.
- Rollback is reversible.
- Existing public schema counts remain unchanged.
- Existing business data counts remain unchanged.

## 9. Current Status

DESIGN REVISION 2 — NOT APPLIED.

No PostgreSQL connection or SQL execution is part of this stage.
