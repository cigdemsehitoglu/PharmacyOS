{{ config(materialized='view', schema='core') }}

with atom_summary as (
    select
        rxcui,
        count(*)::bigint as observed_atom_count,
        count(*) filter (
            where upper(coalesce(ispref, '')) = 'Y'
        )::bigint as preferred_atom_row_count,
        count(distinct sab)::integer as atom_source_vocabulary_count,
        count(distinct tty)::integer as atom_term_type_count,
        string_agg(distinct sab, ' | ' order by sab) as atom_source_vocabularies,
        string_agg(distinct tty, ' | ' order by tty) as atom_term_types,
        count(distinct str) filter (
            where upper(coalesce(ispref, '')) = 'Y'
              and str is not null
        )::integer as preferred_atom_term_candidate_count,
        array_agg(distinct str order by str) filter (
            where upper(coalesce(ispref, '')) = 'Y'
              and str is not null
        ) as preferred_atom_term_candidates,
        min(source_release_date) as atom_release_date_min,
        max(source_release_date) as atom_release_date_max,
        max(loaded_at) as atom_latest_loaded_at
    from {{ ref('stg_public__rxnorm_atoms') }}
    group by rxcui
),

attribute_summary as (
    select
        rxcui,
        count(*)::bigint as observed_attribute_count,
        count(distinct sab)::integer as attribute_source_vocabulary_count,
        count(distinct atn)::integer as attribute_name_count,
        string_agg(distinct sab, ' | ' order by sab) as attribute_source_vocabularies,
        string_agg(distinct atn, ' | ' order by atn) as attribute_names,
        min(source_release_date) as attribute_release_date_min,
        max(source_release_date) as attribute_release_date_max,
        max(loaded_at) as attribute_latest_loaded_at
    from {{ ref('stg_public__rxnorm_attributes') }}
    group by rxcui
)

select
    c.rxcui,
    c.source_release_date,
    c.release_label,
    c.atom_count as declared_atom_count,
    coalesce(a.observed_atom_count, 0) as observed_atom_count,
    coalesce(a.preferred_atom_row_count, 0) as preferred_atom_row_count,
    coalesce(a.atom_source_vocabulary_count, 0) as atom_source_vocabulary_count,
    coalesce(a.atom_term_type_count, 0) as atom_term_type_count,
    a.atom_source_vocabularies,
    a.atom_term_types,
    a.preferred_atom_term_candidate_count,
    a.preferred_atom_term_candidates,
    a.atom_release_date_min,
    a.atom_release_date_max,
    a.atom_latest_loaded_at,
    coalesce(x.observed_attribute_count, 0) as observed_attribute_count,
    coalesce(x.attribute_source_vocabulary_count, 0) as attribute_source_vocabulary_count,
    coalesce(x.attribute_name_count, 0) as attribute_name_count,
    x.attribute_source_vocabularies,
    x.attribute_names,
    x.attribute_release_date_min,
    x.attribute_release_date_max,
    x.attribute_latest_loaded_at,
    c.loaded_at as concept_loaded_at
from {{ ref('stg_public__rxnorm_concepts') }} c
left join atom_summary a
    on c.rxcui = a.rxcui
left join attribute_summary x
    on c.rxcui = x.rxcui
