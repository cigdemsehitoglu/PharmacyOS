{{ config(materialized='view', schema='core') }}

select
    t.taxonomy_id,
    p.provider_id,
    t.npi,
    t.taxonomy_code,
    t.is_primary_taxonomy,
    case
        when t.is_primary_taxonomy is true then 'SOURCE_FLAGGED_PRIMARY'
        when t.is_primary_taxonomy is false then 'SOURCE_FLAGGED_NON_PRIMARY'
        else 'SOURCE_FLAG_UNSPECIFIED'
    end as taxonomy_association_primary_status,
    p.taxonomy_code as provider_record_taxonomy_code,
    p.is_primary_taxonomy as provider_record_primary_taxonomy_flag,
    t.created_at as association_created_at
from {{ ref('stg_public__nppes_provider_taxonomies') }} t
left join {{ ref('dim_healthcare_provider') }} p
    on t.npi = p.npi
