{{ config(materialized='view', schema='staging') }}

select
    "ingredient_id",
    "product_id",
    "ingredient_name",
    "strength"
from {{ source('pharmacyos', 'drug_ingredients') }}
