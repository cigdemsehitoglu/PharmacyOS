{{ config(materialized='view', schema='intermediate') }}

select
    lp.label_product_id,
    lp.set_id,
    lp.product_id,
    lp.ndc as relationship_ndc,
    l.document_id,
    l.title as label_title,
    l.published_date,
    l.manufacturer as label_manufacturer,
    l.category as label_category,
    l.source_filename,
    l.loaded_at as label_loaded_at,
    p.ndc as product_ndc,
    p.product_name,
    p.brand_name,
    p.generic_name,
    p.manufacturer as product_manufacturer,
    p.spl_id as product_spl_id,
    case
        when l.set_id is null then 'LABEL_NOT_FOUND'
        else 'LABEL_MATCHED'
    end as label_match_status,
    case
        when p.product_id is null then 'PRODUCT_NOT_FOUND'
        else 'PRODUCT_MATCHED'
    end as product_match_status,
    case
        when lp.ndc is null or p.ndc is null then 'NOT_COMPARABLE'
        when lp.ndc = p.ndc then 'EXACT_NDC_MATCH'
        else 'NDC_DIFFERENCE'
    end as ndc_match_status,
    case
        when l.document_id is null or p.spl_id is null
            then 'NOT_COMPARABLE'
        when l.document_id = p.spl_id
            then 'EXACT_SPL_IDENTIFIER_MATCH'
        else 'SPL_IDENTIFIER_DIFFERENCE'
    end as document_id_product_spl_id_status
from {{ ref('stg_public__dailymed_label_products') }} lp
left join {{ ref('stg_public__dailymed_labels') }} l
    on lp.set_id = l.set_id
left join {{ ref('stg_public__products') }} p
    on lp.product_id = p.product_id
