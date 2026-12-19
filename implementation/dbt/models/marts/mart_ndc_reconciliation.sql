{{ config(materialized='view', schema='marts') }}

select
    b.crosswalk_id,
    b.package_id,
    b.product_id,
    b.rxcui,
    p.ndc as product_ndc,
    p.product_name,
    p.brand_name,
    p.generic_name,
    pk.package_ndc,
    pk.package_description,
    b.fda_package_ndc_raw,
    b.fda_ndc_normalized,
    b.rxnorm_ndc_raw,
    b.rxnorm_ndc_normalized,
    b.evidence_source,
    b.match_method,
    b.match_status,
    b.source_release_date,
    b.package_match_status,
    b.product_match_status,
    b.package_ndc_evidence_status,
    c.release_label as rxnorm_release_label,
    c.source_release_date as rxnorm_concept_release_date,
    c.preferred_atom_term_candidates,
    c.observed_atom_count,
    c.observed_attribute_count,
    (b.rxcui is not null) as has_rxnorm_concept_reference
from {{ ref('bridge_package_rxnorm') }} b
left join {{ ref('dim_drug_product') }} p
    on b.product_id = p.product_id
left join {{ ref('dim_drug_package') }} pk
    on b.package_id = pk.package_id
left join {{ ref('dim_rxnorm_concept') }} c
    on b.rxcui = c.rxcui
