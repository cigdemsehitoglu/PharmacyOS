{{ config(materialized='view', schema='staging') }}

select
    "sale_id",
    "sale_number",
    "sold_at",
    "sale_status",
    "payment_method",
    "total_amount",
    "created_at"
from {{ source('pharmacyos', 'sales') }}
