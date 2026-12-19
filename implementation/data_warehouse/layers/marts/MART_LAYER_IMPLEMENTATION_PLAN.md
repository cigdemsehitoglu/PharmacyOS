# PharmacyOS Mart Layer Implementation Plan

## 1. Scope

The initial Marts release contains five view models built on the deployed Core layer. Two candidate marts remain deferred for evidence and identity reasons.

## 2. Model design

| Model | Grain | Parent/source | Materialization | Status |
|---|---|---|---|---|
| `mart_product_360` | One row per `product_id` | Product dimension plus independent package, label, and RxNorm rollups | View | Prepared |
| `mart_ndc_reconciliation` | One row per `crosswalk_id` | Package-RxNorm bridge and Core dimensions | View | Prepared |
| `mart_dailymed_label_coverage` | One row per `label_product_id` | Product-label bridge and Core dimensions | View | Prepared |
| `mart_rxnorm_terminology` | One row per `rxcui` | RxNorm concept dimension plus crosswalk rollup | View | Prepared |
| `mart_provider_directory` | One row per `provider_id` | Provider dimension plus provider-grain taxonomy rollup | View | Prepared |
| `mart_product_composition` | One row per approved product-ingredient-strength association | Canonical ingredient model | N/A | Blocked on canonical ingredient identity |
| `mart_source_quality` | One row per governed quality check and run/snapshot | Persisted quality execution history | N/A | Blocked on quality history persistence |

## 3. Fan-out prevention

`mart_product_360` aggregates packages, DailyMed relationships, and RxNorm assertions independently to `product_id` before joining them to the product dimension. It must remain one row per product.

`mart_rxnorm_terminology` aggregates crosswalk assertions to `rxcui` before joining the concept dimension. It must remain one row per concept.

`mart_provider_directory` aggregates taxonomy associations to `provider_id` before joining the provider dimension. It must remain one row per provider.

## 4. Validation plan

- Generic dbt tests cover primary mart grain, required keys, and parent relationships.
- Singular tests compare Product 360, RxNorm terminology, and provider directory row counts to their parent dimensions.
- Deployment postflight compares expected relation names, row counts, grains, and the unchanged `public` baseline.
- KPI values must reconcile to Core-level aggregates before reporting publication.

## 5. Not in scope

No mart is a clinical recommendation or clinical validation system. RxNorm NDC crosswalk rows remain source assertions. NDC equality and DailyMed document/SPL identifier equality remain separate evidence dimensions.


<!-- MARTS_DEPLOYMENT_STATUS_UPDATE_2026-12-17 -->

## Verified deployment update — 2026-12-17

All five initial Mart models are deployed as PostgreSQL views in schema `marts`. Their 25-test quality gate passed. The two remaining analytical candidates stay deferred under their existing approval and evidence requirements.
