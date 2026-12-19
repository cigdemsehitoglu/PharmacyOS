# PharmacyOS Intermediate Layer Implementation Report

**Report date:** 2026-12-17
**Overall status:** `PASS`
**Implementation type:** dbt views and tests
**Database:** `pharmacyos`
**PostgreSQL:** 17.11

## 1. Executive summary

The PharmacyOS intermediate layer was deployed successfully. Four dbt models were materialized as views in the PostgreSQL `intermediate` schema. All four models ran successfully, all 20 assigned dbt tests passed, and independent row-grain checks confirmed the expected record counts, unique keys, and absence of null grain keys.

The deployed models contain 594,581 rows in total. The existing `public` source schema was preserved. No core or mart model was deployed as part of this run.

## 2. Deployment outcome

| Measure | Result | Status |
|---|---:|---|
| Intermediate models selected | 4 | PASS |
| Intermediate models run | 4 | PASS |
| Model run warnings | 0 | PASS |
| Model run errors | 0 | PASS |
| Model run skipped | 0 | PASS |
| Intermediate tests selected | 20 | PASS |
| Intermediate tests passed | 20 | PASS |
| Test warnings | 0 | PASS |
| Test errors | 0 | PASS |
| Test skipped | 0 | PASS |
| Test no-op | 0 | PASS |
| Total intermediate rows | 594,581 | PASS |

The test selection was checked using dbt's `eager` indirect-selection mode and returned exactly 20 tests for the four intermediate models.

## 3. Model-level results

| Model | Materialization | Grain key | Rows | Distinct grain | Null grain | dbt tests |
|---|---|---|---:|---:|---:|---:|
| `int_product_package` | View | `package_id` | 257,248 | 257,248 | 0 | 4 |
| `int_dailymed_label_product` | View | `label_product_id` | 426 | 426 | 0 | 6 |
| `int_rxnorm_package_match` | View | `crosswalk_id` | 336,580 | 336,580 | 0 | 6 |
| `int_rxclass_membership` | View | `membership_id` | 327 | 327 | 0 | 4 |
| **Total** |  |  | **594,581** | **594,581** | **0** | **20** |

For each model, the deployed row count equals the distinct grain-key count, and the null grain-key count is zero.

## 4. Model descriptions and evidence rules

### 4.1 `int_product_package`

**Sources:** `staging.stg_public__product_packages`, `staging.stg_public__products`
**Grain:** One row per package (`package_id`).
**Verified rows:** 257,248.

The model joins each product package to its parent product and carries package attributes alongside product identity and descriptive attributes. A left join and explicit product-match status preserve the package row while making a missing parent product visible. The prior read-only join profile and the deployed grain audit found no missing product, no duplicate package grain, and no row multiplication.

### 4.2 `int_dailymed_label_product`

**Sources:** `staging.stg_public__dailymed_label_products`, `staging.stg_public__dailymed_labels`, `staging.stg_public__products`
**Grain:** One row per DailyMed label-product relationship (`label_product_id`).
**Verified rows:** 426.

The model retains label and product attributes and exposes separate statuses for label lookup, product lookup, relationship NDC comparison, and the DailyMed `document_id` versus product `spl_id` comparison. The comparison output field is named `document_id_product_spl_id_status`.

**Evidence rule:** Exact NDC matching must not be conflated with document/SPL identifier corroboration. The 426 exact NDC relationships and the separate document/SPL identifier evidence have different meanings and scopes. A comparison status alone does not establish that the two identifiers are authoritative equivalents.

### 4.3 `int_rxnorm_package_match`

**Sources:** `staging.stg_public__rxnorm_fda_package_crosswalk`, `staging.stg_public__product_packages`, `staging.stg_public__products`
**Grain:** One row per FDA-package/RxNorm crosswalk assertion (`crosswalk_id`).
**Verified rows:** 336,580.

The model retains the source crosswalk assertion, release date, match method/status, package reference, product reference, and original NDC evidence fields. Package and product match statuses make unresolved references visible.

**Evidence rule:** The model retains raw and normalized NDC fields separately. A raw NDC comparison must not be described as a normalized NDC validation or as independent clinical confirmation.

### 4.4 `int_rxclass_membership`

**Sources:** `staging.stg_public__rxclass_memberships`, `staging.stg_public__rxclass_classes`, `staging.stg_public__rxclass_source_versions`
**Grain:** One row per RxClass membership (`membership_id`).
**Verified rows:** 327.

The model joins membership rows to the class registry using class type and class ID, and to source-version metadata using relationship source and source version. It preserves the membership sample scope and the source version comparison status.

**Evidence rule:** The 327 membership records belong to the documented stratified sample. They do not establish complete coverage of the 13,362-RxCUI assessment population.

## 5. Pre-deployment controls

The read-only database preflight passed before model execution:

- Database name was `pharmacyos`.
- Read-only transaction status was `on`.
- All 21 staging views were present.
- The `intermediate`, `core`, and `marts` schemas were empty before deployment.
- The `public` schema contained 21 tables and 0 views.
- Exactly 4 intermediate models and 20 intermediate tests were selected.

## 6. Post-deployment state

Verified by the reported dbt execution and independent read-only checks:

- Four intermediate model runs passed.
- Twenty intermediate tests passed.
- Expected row counts and grain uniqueness passed for all four models.
- Staging remained present with 21 views.
- The `public` baseline remained 21 tables and 0 views.
- Core and marts were not run.
- No source-table changes were performed.

## 7. Related layer status

| Layer | Implemented relations | Tests | Status |
|---|---:|---:|---|
| Staging | 21 views | 161 PASS | `PASS` |
| Intermediate | 4 views | 20 PASS | `PASS` |
| Core | 0 | Not run | `PENDING_IMPLEMENTATION` |
| Marts | 0 | Not run | `PENDING_IMPLEMENTATION` |

## 8. Deferred and blocked work

| Candidate | Status | Reason |
|---|---|---|
| `int_product_ingredient` | `BLOCKED_CANONICAL_INGREDIENT_IDENTITY` | Canonical ingredient identity and source mappings have not been approved. |
| `int_provider_taxonomy` | `REVIEW_REQUIRED` | 2,303 providers have taxonomy associations but no primary association; do not assign one automatically. |
| `int_sales_line` | `BLOCKED_NO_SOURCE_DATA` | Sales and sale-item operational tables were confirmed empty. |
| `int_inventory_movement` | `BLOCKED_NO_SOURCE_DATA` | Inventory movement and stock-lot operational tables were confirmed empty. |

These candidates were not deployed and are not included in the four-model / 594,581-row deployment total.

## 9. Audit evidence

| Evidence | Path |
|---|---|
| Intermediate execution log | `implementation/data_warehouse/audit/DBT_INTERMEDIATE_DEPLOYMENT_20261217_123557.log` |
| Staging test log | `implementation/data_warehouse/audit/DBT_STAGING_TESTS_20261217_123315.log` |
| dbt manifest | `implementation/dbt/target/manifest.json` |
| Migration 001 execution record | `implementation/data_warehouse/audit/` |

The model-level and test-level results in this report reflect the user-provided execution output from 2026-12-17. The source logs remain the detailed execution evidence.

## 10. Safety and change record

- Existing `public` source tables altered: **No**.
- Existing `public` source rows changed: **No**.
- Staging models rebuilt during intermediate deployment: **No**.
- Intermediate models created as views: **Yes, 4**.
- Intermediate tests executed: **Yes, 20**.
- Core models executed: **No**.
- Mart models executed: **No**.
- Great Expectations executed: **No**.
- Airflow started: **No**.

## 11. Next steps

1. Preserve the validated staging and intermediate models.
2. Complete the core readiness audit and review exact source columns and entity grains.
3. Build core views only where identity rules are approved.
4. Keep ingredient canonicalization blocked until source mapping decisions are documented.
5. Resolve provider-taxonomy reporting semantics without inventing primary associations.
6. Define and validate mart KPIs before implementation.
7. Add Great Expectations and Airflow runtime execution only after their environments and ownership controls are ready.
