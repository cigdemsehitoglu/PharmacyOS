# PharmacyOS Core Deployment Report

- Timestamp: 2026-12-17T13:08:55.784258+03:00
- Database: pharmacyos
- PostgreSQL: 17.11
- Execution role: postgres
- dbt Core run return code: 0
- dbt Core run summary: `{'pass': 8, 'warn': 0, 'error': 0, 'skip': 0, 'no_op': 0, 'total': 8}`
- dbt Core test return code: 0
- dbt Core test summary: `{'pass': 36, 'warn': 0, 'error': 0, 'skip': 0, 'no_op': 0, 'total': 36}`

## Core model row counts and grains

| Model | Rows | Distinct grain | Null grain | Expected | Status |
|---|---:|---:|---:|---:|---|
| `dim_drug_product` | 136485 | 136485 | 0 | 136485 | PASS |
| `dim_drug_package` | 257248 | 257248 | 0 | 257248 | PASS |
| `dim_spl_label` | 303 | 303 | 0 | 303 | PASS |
| `dim_rxnorm_concept` | 83087 | 83087 | 0 | 83087 | PASS |
| `dim_healthcare_provider` | 112753 | 112753 | 0 | 112753 | PASS |
| `bridge_product_label` | 426 | 426 | 0 | 426 | PASS |
| `bridge_package_rxnorm` | 336580 | 336580 | 0 | 336580 | PASS |
| `bridge_provider_taxonomy` | 187237 | 187237 | 0 | 187237 | PASS |

## Postflight checks

- EIGHT_CORE_VIEWS_PRESENT: PASS
- ALL_EIGHT_GRAIN_RESULTS_AVAILABLE: PASS
- ALL_CORE_ROW_COUNTS_AND_GRAINS_PASS: PASS
- PROVIDER_TAXONOMY_COMPOSITE_GRAIN_PASS: PASS
- DAILYMED_EVIDENCE_ALIAS_PRESENT: PASS
- RXNORM_PREFERRED_TERM_CANDIDATES_ARE_ARRAY: PASS
- RXNORM_BRIDGE_CONCEPT_COVERAGE_PASS: PASS
- PUBLIC_TABLES_STILL_21: PASS
- PUBLIC_VIEWS_STILL_ZERO: PASS
- POSTFLIGHT_READ_ONLY: PASS
- DBT_CORE_RUN_PASS: PASS
- DBT_CORE_TESTS_PASS: PASS

## Evidence notes

- Provider taxonomy pair check: `{'row_count': 187237, 'distinct_pairs': 187237, 'null_pairs': 0}`
- RxNorm bridge missing concept count: `0`
- DailyMed evidence alias column count: `1`
- Public table count after deployment: 21
- Public view count after deployment: 0
- Existing public source tables were not targeted by Core dbt models.
- Ingredient canonicalization models remain blocked and were not deployed.
- Intermediate models were not rebuilt by the Core deployment command.
- Marts models were not deployed.

## Execution log

- `DBT_CORE_DEPLOYMENT_20261217_130855.log`

## Final status: PASS

- Database modified by approved Core view deployment: True
- Public source tables modified: False
- Migration executed by this script: False
- Airflow started: False
- Great Expectations executed: False
