# PharmacyOS Core Layer Deployment Completion Report

- Deployment evidence timestamp: 2026-12-17T13:08:55.784258+03:00
- Deployment status: **PASS**
- Database: `pharmacyos` (PostgreSQL 17.11)
- Materialization: PostgreSQL views
- Core models deployed: 8
- Core dbt tests: 36 PASS, 0 WARN, 0 ERROR, 0 SKIP, 0 NO-OP
- dbt model run: 8 PASS, 0 WARN, 0 ERROR, 0 SKIP
- Source `public` schema: 21 tables, 0 views after deployment
- Original staging models: 21 retained
- Intermediate models: 4 retained
- Marts models deployed: 0
- Ingredient identity models deployed: 0 (remain blocked)

## Deployed Core models

| Model | Grain key | Rows | Distinct grain | Null grain | Status |
|---|---|---:|---:|---:|---|
| `bridge_package_rxnorm` | `crosswalk_id` | 336580 | 336580 | 0 | PASS |
| `bridge_product_label` | `label_product_id` | 426 | 426 | 0 | PASS |
| `bridge_provider_taxonomy` | `taxonomy_id` | 187237 | 187237 | 0 | PASS |
| `dim_drug_package` | `package_id` | 257248 | 257248 | 0 | PASS |
| `dim_drug_product` | `product_id` | 136485 | 136485 | 0 | PASS |
| `dim_healthcare_provider` | `provider_id` | 112753 | 112753 | 0 | PASS |
| `dim_rxnorm_concept` | `rxcui` | 83087 | 83087 | 0 | PASS |
| `dim_spl_label` | `set_id` | 303 | 303 | 0 | PASS |

## Deployment checks

- ALL_CORE_ROW_COUNTS_AND_GRAINS_PASS: PASS
- ALL_EIGHT_GRAIN_RESULTS_AVAILABLE: PASS
- DAILYMED_EVIDENCE_ALIAS_PRESENT: PASS
- DBT_CORE_RUN_PASS: PASS
- DBT_CORE_TESTS_PASS: PASS
- EIGHT_CORE_VIEWS_PRESENT: PASS
- POSTFLIGHT_READ_ONLY: PASS
- PROVIDER_TAXONOMY_COMPOSITE_GRAIN_PASS: PASS
- PUBLIC_TABLES_STILL_21: PASS
- PUBLIC_VIEWS_STILL_ZERO: PASS
- RXNORM_BRIDGE_CONCEPT_COVERAGE_PASS: PASS
- RXNORM_PREFERRED_TERM_CANDIDATES_ARE_ARRAY: PASS

## Evidence and governance decisions

- RxNorm crosswalk rows have complete RXCUI parent coverage in the deployment preflight.
- RxNorm atoms and attributes were aggregated by RXCUI before joining to the concept dimension; the concept grain remains one row per RXCUI.
- Preferred atom-term candidates are stored as a PostgreSQL text array, not a delimited string.
- DailyMed exact NDC evidence remains separate from `document_id` versus product `spl_id` comparison.
- Provider taxonomy retains source primary flags; no primary taxonomy was inferred for the 2,303 known cases without a primary association.
- Canonical ingredient identity models remain blocked pending approved mappings.
- Sales, stock lots, inventory movements, and supplier operational models remain out of scope because operational source tables were confirmed empty.
- RxClass remains a stratified sample and is not represented as complete RXCUI coverage.

## Source evidence

- Original deployment report: `implementation/data_warehouse/audit/CORE_DEPLOYMENT_REPORT_20261217_130855.md`
- Execution log: `implementation/data_warehouse/audit/DBT_CORE_DEPLOYMENT_20261217_130855.log`

## Safety status

- Public source tables modified: False
- Migrations executed by Core deployment: False
- Staging/intermediate models rebuilt by Core deployment: False
- Airflow started: False
- Great Expectations executed: False

<!-- CORE_TEST_CLOSURE_2026-12-17 -->

## Core test closure — 2026-12-17

- Core view deployment: 8/8 PASS.
- Core data tests: 36/36 PASS.
- Warnings: 0.
- Errors: 0.
- Skipped: 0.
- No-op: 0.

Evidence: implementation/data_warehouse/audit/DBT_CORE_DEPLOYMENT_20261217_130855.log

The three Core-to-Marts reconciliation tests are included separately in the 25-test Marts total.
