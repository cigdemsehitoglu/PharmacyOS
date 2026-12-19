# PharmacyOS Intermediate Exception Drilldown

Generated: 2026-12-16T19:42:20.362826+00:00

Read-only transaction: on

## provider_taxonomy_categories

| category | provider_count |
| --- | --- |
| EXACT_PRIMARY_MATCH | 110450 |
| NO_PRIMARY_ASSOCIATION | 2303 |

## sales_status_distribution

No rows returned.

## sales_line_lot_product_mismatch

| count |
| --- |
| 0 |

## sales_line_null_or_nonpositive_values

| null_quantity | nonpositive_quantity | null_unit_price | negative_unit_price | null_line_total |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |

## stock_lot_anomalies

| negative_received | negative_on_hand | expiration_before_received | null_product_id | null_supplier_id |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |

## inventory_movement_types

No rows returned.

## inventory_movement_lot_product_mismatch

| count |
| --- |
| 0 |

## inventory_movement_sale_missing

| count |
| --- |
| 0 |

## inventory_movement_null_fields

| null_movement_type | null_quantity_change | null_movement_date |
| --- | --- | --- |
| 0 | 0 | 0 |

## Safety

- Aggregate diagnostics only.
- No individual provider or customer identifiers exported.
- No source records modified.
- No dbt execution or migrations performed.
