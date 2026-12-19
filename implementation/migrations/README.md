# PostgreSQL Migration Workspace

## Migration 001: isolated analytical schemas

Migration 001 is a reviewed, reversible change that creates only these dedicated schemas:

- `staging`
- `intermediate`
- `core`
- `marts`

It also creates `pharmacyos_admin.schema_migrations` as an audit ledger. It does not create, alter, or remove objects in `public`.

## Mandatory sequence

1. Run `000_preflight_analytics_schemas.sql` in a read-only session and save the complete output.
2. Confirm the database is `pharmacyos`, PostgreSQL is the reviewed 17.11 baseline, and the execution role has the required database `CREATE` privilege.
3. Confirm `pharmacyos_admin`, `staging`, `intermediate`, `core`, and `marts` do not already exist. Migration 001 intentionally stops if any of them exists; do not manually bypass this guard.
4. Review the UP and DOWN SQL and take an approved backup/snapshot.
5. Obtain explicit approval for the DDL execution step. The scaffold and audit scripts never execute migrations.
6. Apply the UP file as a single transaction using an approved SQL client.
7. Run `001_postflight_analytics_schemas.sql` read-only. Confirm the four analytical schemas and the admin ledger exist, the new analytical schemas are empty, and the `public` table/view baseline remains 21/0.
8. Only after postflight passes should dbt be configured for a separate review and first model build.

## Rollback behavior

The DOWN file drops only schemas recorded in the migration ledger. It uses `DROP SCHEMA` without `CASCADE`; PostgreSQL will refuse to drop a non-empty schema. This is intentional. If dbt views or other objects have been created, rollback must stop until those objects are separately reviewed and removed through an approved process.

The `pharmacyos_admin` schema and migration ledger are retained after rollback for auditability. Do not delete them as routine cleanup.

## Source protection

No source table in `public` is altered, updated, deleted, truncated, or dropped. Never change the source schema as part of this migration.

<!-- POSTGRESQL_MIGRATION_STATE_2026-12-17 -->

## Applied migration state — 2026-12-17

Migration `001_create_analytics_schemas` is already applied to the
`pharmacyos` database. Its application is recorded in
`pharmacyos_admin.schema_migrations`.

The applied migration created the `staging`, `intermediate`, `core`,
and `marts` schemas. The live deployment contains 21, 4, 8, and 5
views in those schemas respectively.

The original two-schema-only preparation scope was superseded by this
applied four-schema migration. Do not rerun migration 001.

### Rollback status

Rollback has not been executed. The DOWN migration checks the database
target, read-write state, ledger record, and recorded schema list.
It uses `DROP SCHEMA` without `CASCADE`; non-empty schemas containing
deployed relations prevent rollback. The migration ledger schema is
retained by the rollback script.

**Do not run rollback while deployed analytics views exist.**
No migration or rollback is pending as part of this audit.
