{{ config(materialized='view', schema='staging') }}

select
    "lot_id",
    "product_id",
    "supplier_id",
    "lot_number",
    "quantity_received",
    "quantity_on_hand",
    "unit_cost",
    "received_date",
    "expiration_date",
    "created_at"
from {{ source('pharmacyos', 'stock_lots') }}
