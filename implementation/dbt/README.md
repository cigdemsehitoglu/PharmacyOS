# PharmacyOS Data Warehouse dbt Project

## Scope

This project defines source-backed staging views for the 21 existing
PharmacyOS PostgreSQL public tables.

## Architecture

Source PostgreSQL -> Staging -> Intermediate -> Core -> Marts

Only staging models are generated in this initial implementation.

## Safety

- Source tables are not copied or modified.
- Staging models are views.
- No database migrations have been executed.
- No dbt run or dbt build has been executed.
- profiles.yml contains parse-only placeholder credentials.
- Replace the local profile with secure environment-based credentials
  before any database-connected dbt command.

## Validation

The first validation target is dbt parse. Database-connected execution
requires a separately reviewed connection configuration and approval.
