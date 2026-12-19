{{ config(materialized='view', schema='staging') }}

select
    "label_product_id",
    "set_id",
    "product_id",
    "ndc"
from {{ source('pharmacyos', 'dailymed_label_products') }}
