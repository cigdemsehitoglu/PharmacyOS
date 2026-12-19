# dbt Intermediate Models

**Status:** 4 views deployed and validated on 2026-12-17.

## Deployed models

| Model | Grain | Source relations | Rows | Tests |
|---|---|---|---:|---:|
| `int_product_package` | `package_id` | `stg_public__product_packages`, `stg_public__products` | 257,248 | 4 PASS |
| `int_dailymed_label_product` | `label_product_id` | `stg_public__dailymed_label_products`, `stg_public__dailymed_labels`, `stg_public__products` | 426 | 6 PASS |
| `int_rxnorm_package_match` | `crosswalk_id` | `stg_public__rxnorm_fda_package_crosswalk`, `stg_public__product_packages`, `stg_public__products` | 336,580 | 6 PASS |
| `int_rxclass_membership` | `membership_id` | `stg_public__rxclass_memberships`, `stg_public__rxclass_classes`, `stg_public__rxclass_source_versions` | 327 | 4 PASS |

All four models use `materialized='view'` and `schema='intermediate'`. Deployment results were 4 PASS / 0 WARN / 0 ERROR / 0 SKIP. All 20 tests passed with 0 warnings, 0 errors, 0 skips, and 0 no-op tests.

## Implementation rules

- Preserve source keys, evidence fields, source versions, and relationship grain.
- Keep NDC relationship evidence separate from DailyMed document/SPL identifier comparison.
- Do not treat raw NDC equality as normalized NDC proof.
- Preserve RxClass sample scope; 327 rows are not full population coverage.
- Do not add canonical ingredient logic until approved mappings exist.
- Do not infer primary provider taxonomy for the 2,303 providers without a primary association.
- Keep operational intermediate candidates blocked while their source tables are empty.

## Deferred candidate models

- `int_product_ingredient`: blocked on canonical ingredient identity.
- `int_provider_taxonomy`: review required for primary-taxonomy semantics.
- `int_sales_line`: blocked because operational source tables are empty.
- `int_inventory_movement`: blocked because operational source tables are empty.

## Execution evidence

`implementation/data_warehouse/audit/DBT_INTERMEDIATE_DEPLOYMENT_20261217_123557.log`
