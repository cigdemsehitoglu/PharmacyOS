{{ config(materialized='view', schema='marts') }}

with crosswalk_rollup as (
    select
        rxcui,
        count(*)::bigint as crosswalk_assertion_count,
        count(distinct package_id)::bigint as distinct_package_count,
        count(distinct product_id)::bigint as distinct_product_count,
        count(*) filter (
            where match_status = 'DIRECT_SOURCE_NDC_ASSERTION'
        )::bigint as direct_source_ndc_assertion_count
    from {{ ref('bridge_package_rxnorm') }}
    group by rxcui
)

select
    c.rxcui,
    c.source_release_date,
    c.release_label,
    c.declared_atom_count,
    c.observed_atom_count,
    c.preferred_atom_row_count,
    c.atom_source_vocabulary_count,
    c.atom_term_type_count,
    c.atom_source_vocabularies,
    c.atom_term_types,
    c.preferred_atom_term_candidate_count,
    c.preferred_atom_term_candidates,
    c.atom_release_date_min,
    c.atom_release_date_max,
    c.observed_attribute_count,
    c.attribute_source_vocabulary_count,
    c.attribute_name_count,
    c.attribute_source_vocabularies,
    c.attribute_names,
    c.attribute_release_date_min,
    c.attribute_release_date_max,
    c.concept_loaded_at,
    coalesce(x.crosswalk_assertion_count, 0)::bigint as crosswalk_assertion_count,
    coalesce(x.distinct_package_count, 0)::bigint as distinct_package_count,
    coalesce(x.distinct_product_count, 0)::bigint as distinct_product_count,
    coalesce(x.direct_source_ndc_assertion_count, 0)::bigint
        as direct_source_ndc_assertion_count,
    (c.observed_atom_count > 0) as has_observed_atoms,
    (c.observed_attribute_count > 0) as has_observed_attributes,
    case
        when c.observed_attribute_count > 0 then 'OBSERVED_ATTRIBUTES'
        else 'NO_OBSERVED_ATTRIBUTES'
    end as attribute_coverage_status,
    (coalesce(x.crosswalk_assertion_count, 0) > 0) as has_package_ndc_assertion
from {{ ref('dim_rxnorm_concept') }} c
left join crosswalk_rollup x
    on c.rxcui = x.rxcui
