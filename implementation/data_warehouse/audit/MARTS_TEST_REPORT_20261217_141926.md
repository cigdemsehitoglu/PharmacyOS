# PharmacyOS Marts Test Report

- Timestamp: 20261217_141926
- Database: pharmacyos
- Exact test selection: True
- Direct Marts tests: 22
- Cross-layer tests: 3
- Selected tests: 25
- dbt return code: 0
- Test summary: `{'PASS': 25, 'WARN': 0, 'ERROR': 0, 'SKIP': 0, 'NO_OP': 0, 'TOTAL': 25}`
- Schema postflight: PASS
- Grain postflight: PASS
- Final status: PASS

## Mart Grain Results

| Model | Expected rows | Actual rows | Distinct grain | Null grain |
|---|---:|---:|---:|---:|
| mart_product_360 | 136485 | 136485 | 136485 | 0 |
| mart_ndc_reconciliation | 336580 | 336580 | 336580 | 0 |
| mart_dailymed_label_coverage | 426 | 426 | 426 | 0 |
| mart_rxnorm_terminology | 83087 | 83087 | 83087 | 0 |
| mart_provider_directory | 112753 | 112753 | 112753 | 0 |

## Scope

- Only Marts tests were selected.
- Staging, Intermediate, and Core tests were not rerun.
- No model deployment command was executed in this step.
- No migration was executed.
- Test failure persistence was disabled for selected tests.

- Test log: `MARTS_TEST_EXECUTION_20261217_141926.log`
