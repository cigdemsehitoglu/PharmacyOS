{{ config(materialized='view', schema='staging') }}

select
    "supplier_id",
    "supplier_name",
    "contact_name",
    "email",
    "phone",
    "address",
    "is_active",
    "created_at"
from {{ source('pharmacyos', 'suppliers') }}
