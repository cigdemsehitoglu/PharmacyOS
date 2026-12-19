{{ config(materialized='view', schema='intermediate') }}

select
    cw.crosswalk_id,
    cw.package_id,
    cw.product_id,
    cw.ndc_assertion_id,
    cw.fda_package_ndc_raw,
    cw.fda_ndc_normalized,
    cw.rxnorm_ndc_raw,
    cw.rxnorm_ndc_normalized,
    cw.rxnorm_rxcui,
    cw.evidence_source,
    cw.match_method,
    cw.match_status,
    cw.source_release_date,
    cw.loaded_at,
    pp.package_ndc as source_package_ndc,
    p.ndc as source_product_ndc,
    case
        when pp.package_id is null then 'PACKAGE_NOT_FOUND'
        else 'PACKAGE_MATCHED'
    end as package_match_status,
    case
        when p.product_id is null then 'PRODUCT_NOT_FOUND'
        else 'PRODUCT_MATCHED'
    end as product_match_status,
    case
        when pp.package_ndc is null or cw.fda_package_ndc_raw is null
            then 'NOT_COMPARABLE'
        when pp.package_ndc = cw.fda_package_ndc_raw
            then 'EXACT_RAW_NDC_MATCH'
        else 'RAW_NDC_DIFFERENCE'
    end as package_ndc_evidence_status
from {{ ref('stg_public__rxnorm_fda_package_crosswalk') }} cw
left join {{ ref('stg_public__product_packages') }} pp
    on cw.package_id = pp.package_id
left join {{ ref('stg_public__products') }} p
    on cw.product_id = p.product_id
