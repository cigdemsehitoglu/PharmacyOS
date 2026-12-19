{{ config(materialized='view', schema='staging') }}

select
    "ndc_assertion_id",
    "attribute_hash",
    "rxcui",
    "rxaui",
    "stype",
    "code",
    "atui",
    "source_sab",
    "ndc_raw",
    "ndc_normalized",
    "suppress",
    "source_release_date",
    "loaded_at"
from {{ source('pharmacyos', 'rxnorm_ndc_crosswalk') }}
