# PharmacyOS Mart Deployment Runbook

## Prerequisites

1. Confirm the current dbt manifest contains 21 staging, 4 intermediate, 8 Core, and 5 Marts models.
2. Confirm the Core deployment has passed and the Core schema contains the expected eight views.
3. Confirm the Marts schema is empty before the first deployment. If any target mart already exists, stop and inspect it; do not use `--full-refresh` or drop relations.
4. Confirm all five mart models are configured as views in schema `marts`.
5. Resolve the exact dbt test selection and confirm the expected mart-owned test inventory before running tests.
6. Run `dbt parse` before any database-connected command.

## Deployment order

Run the five Marts models only after the read-only preflight passes. Run only tests owned by the Marts layer, using the dbt indirect-selection strategy verified through `dbt ls`. Do not select all tests indiscriminately.

## Postflight

- Confirm five expected mart views exist and no unexpected mart relations were created.
- Compare `mart_product_360` row count to `core.dim_drug_product`.
- Compare `mart_rxnorm_terminology` row count to `core.dim_rxnorm_concept`.
- Compare `mart_provider_directory` row count to `core.dim_healthcare_provider`.
- Verify mart grains are unique and non-null.
- Verify DailyMed mart count remains 426 and NDC and document/SPL statuses are separate.
- Verify NDC reconciliation count remains 336,580.
- Verify `public` remains 21 tables and zero views.
- Retain the dbt run/test log and postflight report.

## Rollback

Do not automate a DROP or rollback. If a mart deployment fails, retain the relations and logs, inspect their definitions and dependencies, and prepare a separately reviewed migration or targeted replacement plan. Never use `CASCADE`.
