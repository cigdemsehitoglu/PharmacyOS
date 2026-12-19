{{ config(materialized='view', schema='intermediate') }}

select
    m.membership_id,
    m.query_rxcui,
    m.member_rxcui,
    m.member_name,
    m.member_tty,
    m.class_type,
    m.class_id,
    m.class_name as membership_class_name,
    m.class_url as membership_class_url,
    m.rela,
    m.rela_source,
    m.source_version as membership_source_version,
    m.version_status as membership_version_status,
    m.sample_scope,
    m.retrieved_at,
    c.class_name as registry_class_name,
    c.class_url as registry_class_url,
    c.source_endpoint,
    c.retrieved_at as class_registry_retrieved_at,
    sv.source_version as registry_source_version,
    sv.version_status as registry_version_status,
    sv.retrieved_at as source_version_registry_retrieved_at,
    case
        when c.class_id is null then 'CLASS_NOT_FOUND'
        else 'CLASS_MATCHED'
    end as class_match_status,
    case
        when sv.rela_source is null then 'SOURCE_VERSION_NOT_FOUND'
        else 'SOURCE_VERSION_MATCHED'
    end as source_version_match_status,
    case
        when sv.source_version is null or m.source_version is null
            then 'NOT_COMPARABLE'
        when sv.source_version = m.source_version
            then 'SOURCE_VERSION_MATCH'
        else 'SOURCE_VERSION_DIFFERENCE'
    end as source_version_comparison_status
from {{ ref('stg_public__rxclass_memberships') }} m
left join {{ ref('stg_public__rxclass_classes') }} c
    on m.class_type = c.class_type
   and m.class_id = c.class_id
left join {{ ref('stg_public__rxclass_source_versions') }} sv
    on m.rela_source = sv.rela_source
   and m.source_version = sv.source_version
