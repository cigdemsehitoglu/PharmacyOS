{{ config(materialized='view', schema='staging') }}

select
    "crosswalk_id",
    "package_id",
    "product_id",
    "ndc_assertion_id",
    "fda_package_ndc_raw",
    "fda_ndc_normalized",
    "rxnorm_ndc_raw",
    "rxnorm_ndc_normalized",
    "rxnorm_rxcui",
    "evidence_source",
    "match_method",
    "match_status",
    "source_release_date",
    "loaded_at"
from {{ source('pharmacyos', 'rxnorm_fda_package_crosswalk') }}
