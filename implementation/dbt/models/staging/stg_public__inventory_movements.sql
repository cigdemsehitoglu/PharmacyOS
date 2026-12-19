{{ config(materialized='view', schema='staging') }}

select
    "movement_id",
    "product_id",
    "lot_id",
    "sale_id",
    "movement_type",
    "quantity_change",
    "movement_date",
    "notes",
    "created_at"
from {{ source('pharmacyos', 'inventory_movements') }}
