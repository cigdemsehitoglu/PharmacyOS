{{ config(materialized='view', schema='core') }}

select
    crosswalk_id,
    package_id,
    product_id,
    ndc_assertion_id,
    rxnorm_rxcui as rxcui,
    fda_package_ndc_raw,
    fda_ndc_normalized,
    rxnorm_ndc_raw,
    rxnorm_ndc_normalized,
    evidence_source,
    match_method,
    match_status,
    source_release_date,
    loaded_at,
    package_match_status,
    product_match_status,
    package_ndc_evidence_status
from {{ ref('int_rxnorm_package_match') }}
