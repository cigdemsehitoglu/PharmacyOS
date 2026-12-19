# PharmacyOS Mart Offline Parse Report

- Timestamp: 2026-12-17T13:59:18.598108+03:00
- dbt parse return code: 0
- Staging models: 21
- Intermediate models: 4
- Core models: 8
- Marts models: 5
- Total models: 38
- Total tests: 242
- Marts tests: 17

## Checks

- STAGING_MODELS_21: PASS
- INTERMEDIATE_MODELS_4: PASS
- CORE_MODELS_8: PASS
- MARTS_MODELS_5: PASS
- MART_NAMES_MATCH_EXPECTED: PASS
- TOTAL_MODELS_38: PASS
- STAGING_TESTS_161: PASS
- INTERMEDIATE_TESTS_20: FAIL
- CORE_TESTS_36: PASS
- MARTS_TESTS_20: FAIL
- TOTAL_TESTS_237: FAIL
- NO_UNCLASSIFIED_TESTS: FAIL
- DBT_SELECTED_MARTS_TESTS_20: FAIL
- MARTS_SCHEMA_ALL_VIEWS: PASS
- MARTS_DEPEND_ONLY_ON_CORE: PASS

## Marts dependencies

- `mart_rxnorm_terminology`: ['model.pharmacyos_dwh.bridge_package_rxnorm', 'model.pharmacyos_dwh.dim_rxnorm_concept']
- `mart_provider_directory`: ['model.pharmacyos_dwh.bridge_provider_taxonomy', 'model.pharmacyos_dwh.dim_healthcare_provider']
- `mart_product_360`: ['model.pharmacyos_dwh.dim_drug_package', 'model.pharmacyos_dwh.bridge_product_label', 'model.pharmacyos_dwh.bridge_package_rxnorm', 'model.pharmacyos_dwh.dim_drug_product']
- `mart_dailymed_label_coverage`: ['model.pharmacyos_dwh.bridge_product_label', 'model.pharmacyos_dwh.dim_spl_label', 'model.pharmacyos_dwh.dim_drug_product']
- `mart_ndc_reconciliation`: ['model.pharmacyos_dwh.bridge_package_rxnorm', 'model.pharmacyos_dwh.dim_drug_product', 'model.pharmacyos_dwh.dim_drug_package', 'model.pharmacyos_dwh.dim_rxnorm_concept']

## Safety

- Database connected: False
- Marts models executed: False
- Core models modified: False
- Migrations executed: False
