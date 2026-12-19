{{ config(materialized='view', schema='marts') }}

with package_rollup as (
    select
        product_id,
        count(*)::bigint as package_count,
        count(distinct package_ndc)::bigint as distinct_package_ndc_count,
        count(*) filter (where sample is true)::bigint as sample_package_count,
        min(package_marketing_start_date) as first_package_marketing_start_date,
        max(package_marketing_start_date) as last_package_marketing_start_date
    from {{ ref('dim_drug_package') }}
    group by product_id
),

dailymed_rollup as (
    select
        product_id,
        count(*)::bigint as label_product_relationship_count,
        count(distinct set_id)::bigint as distinct_dailymed_label_count,
        count(*) filter (
            where ndc_match_status = 'EXACT_NDC_MATCH'
        )::bigint as exact_ndc_relationship_count,
        count(*) filter (
            where document_id_product_spl_id_status = 'EXACT_SPL_IDENTIFIER_MATCH'
        )::bigint as exact_document_spl_identifier_count,
        count(*) filter (
            where document_id_product_spl_id_status = 'SPL_IDENTIFIER_DIFFERENCE'
        )::bigint as document_spl_identifier_difference_count
    from {{ ref('bridge_product_label') }}
    group by product_id
),

rxnorm_rollup as (
    select
        product_id,
        count(*)::bigint as rxnorm_assertion_count,
        count(distinct crosswalk_id)::bigint as distinct_rxnorm_assertion_count,
        count(distinct package_id)::bigint as packages_with_rxnorm_assertions,
        count(distinct rxcui)::bigint as distinct_rxnorm_concept_count,
        count(*) filter (
            where match_status = 'DIRECT_SOURCE_NDC_ASSERTION'
        )::bigint as direct_source_ndc_assertion_count
    from {{ ref('bridge_package_rxnorm') }}
    group by product_id
)

select
    p.product_id,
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
    p.marketing_start_date,
    p.marketing_end_date,
    p.listing_expiration_date,
    p.finished,
    p.is_active,
    p.created_at,
    coalesce(pk.package_count, 0)::bigint as package_count,
    coalesce(pk.distinct_package_ndc_count, 0)::bigint as distinct_package_ndc_count,
    coalesce(pk.sample_package_count, 0)::bigint as sample_package_count,
    pk.first_package_marketing_start_date,
    pk.last_package_marketing_start_date,
    coalesce(dm.label_product_relationship_count, 0)::bigint
        as label_product_relationship_count,
    coalesce(dm.distinct_dailymed_label_count, 0)::bigint
        as distinct_dailymed_label_count,
    coalesce(dm.exact_ndc_relationship_count, 0)::bigint
        as exact_ndc_relationship_count,
    coalesce(dm.exact_document_spl_identifier_count, 0)::bigint
        as exact_document_spl_identifier_count,
    coalesce(dm.document_spl_identifier_difference_count, 0)::bigint
        as document_spl_identifier_difference_count,
    coalesce(rx.rxnorm_assertion_count, 0)::bigint as rxnorm_assertion_count,
    coalesce(rx.distinct_rxnorm_assertion_count, 0)::bigint
        as distinct_rxnorm_assertion_count,
    coalesce(rx.packages_with_rxnorm_assertions, 0)::bigint
        as packages_with_rxnorm_assertions,
    coalesce(rx.distinct_rxnorm_concept_count, 0)::bigint
        as distinct_rxnorm_concept_count,
    coalesce(rx.direct_source_ndc_assertion_count, 0)::bigint
        as direct_source_ndc_assertion_count,
    (coalesce(pk.package_count, 0) > 0) as has_package,
    (coalesce(dm.label_product_relationship_count, 0) > 0) as has_dailymed_relationship,
    (coalesce(rx.rxnorm_assertion_count, 0) > 0) as has_rxnorm_assertion
from {{ ref('dim_drug_product') }} p
left join package_rollup pk
    on p.product_id = pk.product_id
left join dailymed_rollup dm
    on p.product_id = dm.product_id
left join rxnorm_rollup rx
    on p.product_id = rx.product_id
