# PharmacyOS Marts Repair Deployment

- Timestamp: 20261217_141733
- Database: pharmacyos
- dbt return code: 0
- Status: PASS
- Scope: two previously failed Marts models
- Threads: 1
- Existing successful Marts views preserved
- dbt tests executed: No
- Migrations executed: No
- Public schema DDL executed: No

## Marts Views

- mart_dailymed_label_coverage
- mart_ndc_reconciliation
- mart_product_360
- mart_provider_directory
- mart_rxnorm_terminology

## Postflight

- PASS: DBT_RUN_RETURN_CODE
- PASS: DATABASE_STILL_PHARMACYOS
- PASS: ALL_FIVE_MART_VIEWS_EXIST
- PASS: NO_MART_TABLES_OR_OTHER_OBJECTS
- PASS: PUBLIC_HAS_21_TABLES
- PASS: PUBLIC_HAS_ZERO_VIEWS
- PASS: STAGING_HAS_21_VIEWS
- PASS: INTERMEDIATE_HAS_4_VIEWS
- PASS: CORE_HAS_8_VIEWS
- PASS: MARTS_HAS_5_VIEWS

- Log: `MARTS_REPAIR_DEPLOYMENT_20261217_141733.log`
