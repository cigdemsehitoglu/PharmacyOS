# PharmacyOS Marts Layer

The Marts layer publishes consumer-facing analytical views over the reviewed Core layer. All five approved initial models are deployed as PostgreSQL views.

## Verified deployment status — 2026-12-17

**Status: DEPLOYED_AND_TESTED**

- Deployed views: 5 of 5.
- Direct Marts tests: 22.
- Core-to-Marts reconciliation tests: 3.
- Test result: **25 PASS, 0 WARN, 0 ERROR, 0 SKIP, 0 NO-OP**.
- All five model-level row-count and grain checks passed.
- Sum of the five Mart view row counts: **669,331**.
- The `public` source schema remains unchanged.

## Deployed models

| Model | Grain | Verified rows | Status |
|---|---|---:|---|
| `mart_product_360` | `product_id` | 136,485 | DEPLOYED_AND_TESTED |
| `mart_ndc_reconciliation` | `crosswalk_id` | 336,580 | DEPLOYED_AND_TESTED |
| `mart_dailymed_label_coverage` | `label_product_id` | 426 | DEPLOYED_AND_TESTED |
| `mart_rxnorm_terminology` | `rxcui` | 83,087 | DEPLOYED_AND_TESTED |
| `mart_provider_directory` | `npi` | 112,753 | DEPLOYED_AND_TESTED |

## Deferred models

- `mart_product_composition`: blocked pending canonical ingredient mappings and approved combination-product rules.
- `mart_source_quality`: deferred pending persistent quality-history grain, KPI definitions, and ownership approval.

## Evidence

- Deployment log: `implementation/data_warehouse/audit/MARTS_REPAIR_DEPLOYMENT_20261217_141733.log`
- Deployment report: `implementation/data_warehouse/audit/MARTS_REPAIR_DEPLOYMENT_20261217_141733.md`
- Test log: `implementation/data_warehouse/audit/MARTS_TEST_EXECUTION_20261217_141926.log`
- Test report: `implementation/data_warehouse/audit/MARTS_TEST_REPORT_20261217_141926.md`
- SQL backup: `implementation/backups/20261217_141644_marts_ndc_alias_patch/`

The broader Advanced Data Quality disposition remains `PASS_WITH_LIMITATIONS`. Marts deployment success does not remove existing source-data limitations.
