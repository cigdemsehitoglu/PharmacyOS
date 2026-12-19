{{ config(materialized='view', schema='core') }}

select
    label_product_id,
    set_id,
    product_id,
    relationship_ndc,
    product_ndc,
    document_id,
    product_spl_id,
    label_title,
    published_date,
    label_manufacturer,
    product_manufacturer,
    label_category,
    source_filename,
    label_loaded_at,
    label_match_status,
    product_match_status,
    ndc_match_status,
    document_id_product_spl_id_status
from {{ ref('int_dailymed_label_product') }}
