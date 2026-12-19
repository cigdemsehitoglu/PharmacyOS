# PharmacyOS Marts Deployment Completion Report

**Date:** 2026-12-17
**Database:** `pharmacyos`
**dbt:** 1.11.17
**PostgreSQL adapter:** 1.11.0
**Status:** DEPLOYED_AND_TESTED

## Deployment result

All five approved initial Marts models were successfully deployed as PostgreSQL views.

| Model | Grain | Verified rows |
|---|---|---:|
| `mart_product_360` | `product_id` | 136,485 |
| `mart_ndc_reconciliation` | `crosswalk_id` | 336,580 |
| `mart_dailymed_label_coverage` | `label_product_id` | 426 |
| `mart_rxnorm_terminology` | `rxcui` | 83,087 |
| `mart_provider_directory` | `npi` | 112,753 |

Total across model outputs: **669,331**. This sum is a deployment inventory metric, not a deduplicated entity count.

## Test results

- Direct Mart model tests: 22.
- Core-to-Marts reconciliation tests: 3.
- Exact eager selection: 25 tests.
- Result: **25 PASS, 0 WARN, 0 ERROR, 0 SKIP, 0 NO-OP**.

## Database protection

- `public`: 21 tables, 0 views.
- `staging`: 21 views.
- `intermediate`: 4 views.
- `core`: 8 views.
- `marts`: 5 views.
- No migration was executed during Marts deployment.
- No DDL was applied to `public`.

## Deferred models

`mart_product_composition` remains blocked pending canonical ingredient identity and combination-product rules.

`mart_source_quality` remains deferred pending persistent quality-history grain and KPI approval.

## Evidence

- `audit/MARTS_REPAIR_DEPLOYMENT_20261217_141733.log`
- `audit/MARTS_REPAIR_DEPLOYMENT_20261217_141733.md`
- `audit/MARTS_TEST_EXECUTION_20261217_141926.log`
- `audit/MARTS_TEST_REPORT_20261217_141926.md`

## Scope

This report closes deployment and testing for the five initial Marts models only. It does not certify Airflow, Great Expectations runtime, Power BI, HTML dashboard, or Excel scorecard delivery.

The overall Advanced Data Quality disposition remains `PASS_WITH_LIMITATIONS`.
