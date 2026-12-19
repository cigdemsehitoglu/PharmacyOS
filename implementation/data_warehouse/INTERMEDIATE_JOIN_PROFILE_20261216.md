# PharmacyOS Intermediate Join Profile

Generated: 2026-12-16T19:41:35.838874+00:00

Database: pharmacyos
Read-only transaction: on

## Results

| Diagnostic | Count |
|---|---:|
| product_package_orphans | 0 |
| product_package_duplicate_package_ndc | 0 |
| product_package_duplicate_package_id | 0 |
| product_ingredient_orphans | 0 |
| product_ingredient_null_keys | 0 |
| product_ingredient_duplicate_combinations | 0 |
| dailymed_label_product_missing_label | 0 |
| dailymed_label_product_missing_product | 0 |
| dailymed_label_product_exact_ndc_matches | 426 |
| dailymed_label_product_digit_only_candidates | 426 |
| rxnorm_crosswalk_missing_package | 0 |
| rxnorm_crosswalk_product_package_mismatch | 0 |
| rxnorm_crosswalk_missing_ndc_assertion | 0 |
| provider_taxonomy_missing_provider | 0 |
| provider_primary_taxonomy_mismatch | 2303 |
| provider_multiple_primary_taxonomies | 0 |
| rxclass_missing_class | 0 |
| rxclass_missing_source_version | 0 |
| sales_line_missing_sale | 0 |
| sales_line_missing_product | 0 |
| sales_line_missing_lot | 0 |
| sales_line_lot_product_mismatch | 0 |
| inventory_movement_missing_product | 0 |
| inventory_movement_missing_lot | 0 |
| inventory_movement_missing_sale | 0 |
| inventory_movement_lot_product_mismatch | 0 |

## Interpretation

Counts are diagnostic results, not automatic data-quality failures.
Digit-only NDC matching is exploratory and does not establish an approved
NDC normalization rule.

No source records were modified. No dbt models were executed.
