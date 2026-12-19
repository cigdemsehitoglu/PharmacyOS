{{ config(materialized='view', schema='marts') }}

select
    b.label_product_id,
    b.set_id,
    b.product_id,
    b.product_ndc,
    p.product_name,
    p.brand_name,
    p.generic_name,
    p.manufacturer as product_manufacturer,
    l.document_id,
    l.title as label_title,
    l.published_date,
    l.manufacturer as label_manufacturer,
    l.category as label_category,
    l.source_filename,
    b.relationship_ndc,
    b.product_spl_id,
    b.label_match_status,
    b.product_match_status,
    b.ndc_match_status,
    b.document_id_product_spl_id_status,
    (b.ndc_match_status = 'EXACT_NDC_MATCH') as has_exact_ndc_match,
    (b.document_id_product_spl_id_status = 'EXACT_SPL_IDENTIFIER_MATCH')
        as has_exact_document_spl_identifier_match,
    (b.document_id_product_spl_id_status = 'SPL_IDENTIFIER_DIFFERENCE')
        as has_document_spl_identifier_difference,
    l.loaded_at as label_loaded_at
from {{ ref('bridge_product_label') }} b
left join {{ ref('dim_spl_label') }} l
    on b.set_id = l.set_id
left join {{ ref('dim_drug_product') }} p
    on b.product_id = p.product_id
