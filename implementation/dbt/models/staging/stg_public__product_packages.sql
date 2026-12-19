{{ config(materialized='view', schema='staging') }}

select
    "package_id",
    "product_id",
    "package_ndc",
    "description",
    "marketing_start_date",
    "sample"
from {{ source('pharmacyos', 'product_packages') }}
