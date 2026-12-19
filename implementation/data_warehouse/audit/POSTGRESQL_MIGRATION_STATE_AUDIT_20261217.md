# PostgreSQL Migration State Audit

**Verification date:** 2026-12-17
**Database:** `pharmacyos`
**Status:** APPLIED_STATE_CONFIRMED

## Applied migration

- Migration: `001_create_analytics_schemas`
- Ledger: `pharmacyos_admin.schema_migrations`
- Ledger record count: 1
- Created schemas: `staging`, `intermediate`, `core`, `marts`.

## Live schema inventory

| Schema | Tables | Views | Materialized views |
|---|---:|---:|---:|
| public | 21 | 0 | 0 |
| staging | 0 | 21 | 0 |
| intermediate | 0 | 4 | 0 |
| core | 0 | 8 | 0 |
| marts | 0 | 5 | 0 |

## Rollback safeguards

- Database guard: PASS.
- Read-write transaction guard: PASS.
- Migration ledger existence and record guard: PASS.
- Recorded schema-list validation: PASS.
- `DROP SCHEMA` has no `CASCADE`.
- Rollback was not executed.
- The currently deployed views make rollback inappropriate.

## Original scope reconciliation

An earlier preparation target described creation of only `staging` and
`intermediate`. The applied migration was expanded to create all four
analytics schemas. The applied database state is authoritative.
Do not rewrite migration 001 or pretend that it is pending.

## Audit outcome

- No migration executed.
- No rollback executed.
- No DDL executed.
- PostgreSQL state unchanged.

The current architecture remains deployed with 38 analytics views.
