{{ config(materialized='view', schema='intermediate') }}

select
    pp.package_id,
    pp.product_id,
    pp.package_ndc,
    pp.description as package_description,
    pp.marketing_start_date as package_marketing_start_date,
    pp.sample,
    p.ndc as product_ndc,
    p.product_name,
    p.brand_name,
    p.generic_name,
    p.dosage_form,
    p.strength,
    p.manufacturer,
    p.product_type,
    p.route,
    p.marketing_category,
    p.application_number,
    p.spl_id,
    case
        when p.product_id is null then 'PRODUCT_NOT_FOUND'
        else 'PRODUCT_MATCHED'
    end as product_match_status
from {{ ref('stg_public__product_packages') }} pp
left join {{ ref('stg_public__products') }} p
    on pp.product_id = p.product_id
