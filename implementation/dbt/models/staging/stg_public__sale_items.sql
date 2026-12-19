{{ config(materialized='view', schema='staging') }}

select
    "sale_item_id",
    "sale_id",
    "product_id",
    "lot_id",
    "quantity",
    "unit_price",
    "line_total"
from {{ source('pharmacyos', 'sale_items') }}
