{{ config(materialized='view', schema='staging') }}

select
    "taxonomy_id",
    "npi",
    "taxonomy_code",
    "is_primary_taxonomy",
    "created_at"
from {{ source('pharmacyos', 'nppes_provider_taxonomies') }}
