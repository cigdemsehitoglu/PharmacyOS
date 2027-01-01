-- A registered RELA source must resolve even when the membership
-- was collected against a different source release. Version comparison is
-- a separate step from looking up the source registry row.

with source_version_evidence as (
    select
        membership_id,
        rela_source,
        membership_source_version,
        registry_source_version,
        source_version_match_status,
        source_version_comparison_status,
        exists (
            select 1
            from {{ ref('stg_public__rxclass_source_versions') }} sv
            where sv.rela_source = membership.rela_source
        ) as source_is_registered
    from {{ ref('int_rxclass_membership') }} as membership
)

select
    membership_id,
    rela_source,
    membership_source_version,
    registry_source_version,
    source_version_match_status,
    source_version_comparison_status
from source_version_evidence
where source_is_registered
  and (
      source_version_match_status <> 'SOURCE_VERSION_MATCHED'
      or (
          membership_source_version is not null
          and registry_source_version is null
      )
      or (
          membership_source_version is not null
          and registry_source_version is not null
          and membership_source_version = registry_source_version
          and source_version_comparison_status <> 'SOURCE_VERSION_MATCH'
      )
      or (
          membership_source_version is not null
          and registry_source_version is not null
          and membership_source_version <> registry_source_version
          and source_version_comparison_status <> 'SOURCE_VERSION_DIFFERENCE'
      )
  )
