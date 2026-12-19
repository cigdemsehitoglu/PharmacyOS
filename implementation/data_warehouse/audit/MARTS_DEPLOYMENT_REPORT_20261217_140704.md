# PharmacyOS Marts Deployment Report

- Timestamp: 20261217_140704
- Database: pharmacyos
- dbt return code: 1
- Deployment status: REVIEW_REQUIRED
- Materialization: views
- dbt tests executed: No
- Migrations executed: No
- Public schema DDL executed: No

## Deployed Marts

- mart_product_360
- mart_provider_directory
- mart_rxnorm_terminology

## Postflight Checks

- FAIL: DBT_RUN_RETURN_CODE
- PASS: DATABASE_STILL_PHARMACYOS
- FAIL: EXACTLY_FIVE_MART_VIEWS
- PASS: NO_MART_TABLES_OR_MATERIALIZED_VIEWS
- PASS: PUBLIC_TABLE_COUNT_UNCHANGED
- PASS: PUBLIC_HAS_NO_VIEWS
- PASS: STAGING_VIEW_COUNT_UNCHANGED
- PASS: INTERMEDIATE_VIEW_COUNT_UNCHANGED
- PASS: CORE_VIEW_COUNT_UNCHANGED
- FAIL: MART_VIEW_COUNT

- Deployment log: `MARTS_DEPLOYMENT_20261217_140704.log`
