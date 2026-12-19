{{ config(materialized='view', schema='core') }}

select
    product_id,
    ndc,
    product_name,
    brand_name,
    generic_name,
    dosage_form,
    strength,
    manufacturer,
    product_type,
    route,
    marketing_category,
    application_number,
    spl_id,
    marketing_start_date,
    marketing_end_date,
    listing_expiration_date,
    finished,
    is_active,
    created_at
from {{ ref('stg_public__products') }}
