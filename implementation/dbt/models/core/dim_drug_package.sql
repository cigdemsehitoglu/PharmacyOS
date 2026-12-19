{{ config(materialized='view', schema='core') }}

select
    package_id,
    product_id,
    package_ndc,
    package_description,
    package_marketing_start_date,
    sample,
    product_match_status
from {{ ref('int_product_package') }}
