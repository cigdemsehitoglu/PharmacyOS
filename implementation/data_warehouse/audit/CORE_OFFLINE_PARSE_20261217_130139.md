# PharmacyOS Core Offline Parse Report

- Timestamp: 2026-12-17T13:01:39.605212+03:00
- dbt parse return code: 0
- Staging models: 21
- Intermediate models: 4
- Core models: 8
- Marts models: 0
- Total models: 33
- Total tests: 217
- Core tests: 36

## Checks

- STAGING_MODELS_21: PASS
- INTERMEDIATE_MODELS_4: PASS
- CORE_MODELS_8: PASS
- CORE_NAMES_MATCH_EXPECTED: PASS
- MARTS_MODELS_ZERO: PASS
- TOTAL_MODELS_33: PASS
- TOTAL_TESTS_217: PASS
- CORE_TESTS_36: PASS
- BLOCKED_INGREDIENT_MODELS_ABSENT: PASS
- ALL_CORE_MODELS_USE_CORE_SCHEMA: PASS
- ALL_CORE_MODELS_USE_VIEWS: PASS
- ALL_CORE_DEPENDENCIES_RESOLVED: PASS

## Model dependencies

- `dim_drug_package`: ['model.pharmacyos_dwh.int_product_package']
- `dim_drug_product`: ['model.pharmacyos_dwh.stg_public__products']
- `dim_spl_label`: ['model.pharmacyos_dwh.stg_public__dailymed_labels']
- `bridge_product_label`: ['model.pharmacyos_dwh.int_dailymed_label_product']
- `bridge_package_rxnorm`: ['model.pharmacyos_dwh.int_rxnorm_package_match']
- `dim_rxnorm_concept`: ['model.pharmacyos_dwh.stg_public__rxnorm_atoms', 'model.pharmacyos_dwh.stg_public__rxnorm_attributes', 'model.pharmacyos_dwh.stg_public__rxnorm_concepts']
- `bridge_provider_taxonomy`: ['model.pharmacyos_dwh.stg_public__nppes_provider_taxonomies', 'model.pharmacyos_dwh.dim_healthcare_provider']
- `dim_healthcare_provider`: ['model.pharmacyos_dwh.stg_public__nppes_providers']

## Safety

- Database connection opened by this audit: False
- Core models executed: False
- Migrations executed: False
- Existing staging/intermediate models modified: False
