-- Verify that Product 360's relationship metrics reconcile to the
-- underlying product, package, DailyMed, and RxNorm models. The mart must
-- preserve its product grain without inflating counts across multi-valued
-- relationships.

with package_metrics as (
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

dailymed_metrics as (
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

rxnorm_metrics as (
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
),

expected as (
    select
        product.product_id,
        coalesce(package.package_count, 0)::bigint as package_count,
        coalesce(package.distinct_package_ndc_count, 0)::bigint
            as distinct_package_ndc_count,
        coalesce(package.sample_package_count, 0)::bigint
            as sample_package_count,
        package.first_package_marketing_start_date,
        package.last_package_marketing_start_date,
        coalesce(dailymed.label_product_relationship_count, 0)::bigint
            as label_product_relationship_count,
        coalesce(dailymed.distinct_dailymed_label_count, 0)::bigint
            as distinct_dailymed_label_count,
        coalesce(dailymed.exact_ndc_relationship_count, 0)::bigint
            as exact_ndc_relationship_count,
        coalesce(dailymed.exact_document_spl_identifier_count, 0)::bigint
            as exact_document_spl_identifier_count,
        coalesce(dailymed.document_spl_identifier_difference_count, 0)::bigint
            as document_spl_identifier_difference_count,
        coalesce(rxnorm.rxnorm_assertion_count, 0)::bigint
            as rxnorm_assertion_count,
        coalesce(rxnorm.distinct_rxnorm_assertion_count, 0)::bigint
            as distinct_rxnorm_assertion_count,
        coalesce(rxnorm.packages_with_rxnorm_assertions, 0)::bigint
            as packages_with_rxnorm_assertions,
        coalesce(rxnorm.distinct_rxnorm_concept_count, 0)::bigint
            as distinct_rxnorm_concept_count,
        coalesce(rxnorm.direct_source_ndc_assertion_count, 0)::bigint
            as direct_source_ndc_assertion_count
    from {{ ref('dim_drug_product') }} as product
    left join package_metrics as package
        on product.product_id = package.product_id
    left join dailymed_metrics as dailymed
        on product.product_id = dailymed.product_id
    left join rxnorm_metrics as rxnorm
        on product.product_id = rxnorm.product_id
)

select
    mart.product_id,
    mart.package_count as actual_package_count,
    expected.package_count as expected_package_count,
    mart.label_product_relationship_count as actual_dailymed_relationship_count,
    expected.label_product_relationship_count as expected_dailymed_relationship_count,
    mart.rxnorm_assertion_count as actual_rxnorm_assertion_count,
    expected.rxnorm_assertion_count as expected_rxnorm_assertion_count
from {{ ref('mart_product_360') }} as mart
inner join expected
    on mart.product_id = expected.product_id
where
    mart.package_count is distinct from expected.package_count
    or mart.distinct_package_ndc_count is distinct from expected.distinct_package_ndc_count
    or mart.sample_package_count is distinct from expected.sample_package_count
    or mart.first_package_marketing_start_date is distinct from expected.first_package_marketing_start_date
    or mart.last_package_marketing_start_date is distinct from expected.last_package_marketing_start_date
    or mart.label_product_relationship_count is distinct from expected.label_product_relationship_count
    or mart.distinct_dailymed_label_count is distinct from expected.distinct_dailymed_label_count
    or mart.exact_ndc_relationship_count is distinct from expected.exact_ndc_relationship_count
    or mart.exact_document_spl_identifier_count is distinct from expected.exact_document_spl_identifier_count
    or mart.document_spl_identifier_difference_count is distinct from expected.document_spl_identifier_difference_count
    or mart.rxnorm_assertion_count is distinct from expected.rxnorm_assertion_count
    or mart.distinct_rxnorm_assertion_count is distinct from expected.distinct_rxnorm_assertion_count
    or mart.packages_with_rxnorm_assertions is distinct from expected.packages_with_rxnorm_assertions
    or mart.distinct_rxnorm_concept_count is distinct from expected.distinct_rxnorm_concept_count
    or mart.direct_source_ndc_assertion_count is distinct from expected.direct_source_ndc_assertion_count
    or mart.has_package is distinct from (expected.package_count > 0)
    or mart.has_dailymed_relationship is distinct from (expected.label_product_relationship_count > 0)
    or mart.has_rxnorm_assertion is distinct from (expected.rxnorm_assertion_count > 0)
