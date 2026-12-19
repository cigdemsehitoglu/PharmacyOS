{{ config(materialized='view', schema='marts') }}

with taxonomy_rollup as (
    select
        provider_id,
        count(*)::bigint as taxonomy_association_count,
        count(distinct taxonomy_code)::bigint as distinct_taxonomy_code_count,
        count(*) filter (
            where is_primary_taxonomy is true
        )::bigint as primary_taxonomy_association_count,
        count(*) filter (
            where is_primary_taxonomy is false
        )::bigint as non_primary_taxonomy_association_count,
        count(*) filter (
            where is_primary_taxonomy is null
        )::bigint as unspecified_primary_flag_count,
        array_agg(distinct taxonomy_code order by taxonomy_code)
            as taxonomy_codes,
        array_agg(distinct taxonomy_code order by taxonomy_code) filter (
            where is_primary_taxonomy is true
        ) as source_flagged_primary_taxonomy_codes
    from {{ ref('bridge_provider_taxonomy') }}
    group by provider_id
)

select
    p.provider_id,
    p.npi,
    p.entity_type,
    p.organization_name,
    p.last_name,
    p.first_name,
    p.middle_name,
    p.credential,
    p.address_line_1,
    p.address_line_2,
    p.city,
    p.state,
    p.postal_code,
    p.country_code,
    p.telephone,
    p.taxonomy_code as provider_record_taxonomy_code,
    p.is_primary_taxonomy as provider_record_primary_taxonomy_flag,
    p.deactivation_date,
    p.reactivation_date,
    p.last_update_date,
    coalesce(t.taxonomy_association_count, 0)::bigint as taxonomy_association_count,
    coalesce(t.distinct_taxonomy_code_count, 0)::bigint as distinct_taxonomy_code_count,
    coalesce(t.primary_taxonomy_association_count, 0)::bigint
        as primary_taxonomy_association_count,
    coalesce(t.non_primary_taxonomy_association_count, 0)::bigint
        as non_primary_taxonomy_association_count,
    coalesce(t.unspecified_primary_flag_count, 0)::bigint
        as unspecified_primary_flag_count,
    t.taxonomy_codes,
    t.source_flagged_primary_taxonomy_codes,
    case
        when coalesce(t.primary_taxonomy_association_count, 0) = 0
            then 'NO_PRIMARY_ASSOCIATION'
        when t.primary_taxonomy_association_count = 1
            then 'ONE_PRIMARY_ASSOCIATION'
        else 'MULTIPLE_PRIMARY_ASSOCIATIONS'
    end as primary_taxonomy_association_status,
    p.created_at as provider_created_at,
    p.updated_at as provider_updated_at
from {{ ref('dim_healthcare_provider') }} p
left join taxonomy_rollup t
    on p.provider_id = t.provider_id
