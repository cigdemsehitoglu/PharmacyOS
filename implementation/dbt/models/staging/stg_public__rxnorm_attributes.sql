{{ config(materialized='view', schema='staging') }}

select
    "attribute_id",
    "source_row_hash",
    "rxcui",
    "lui",
    "sui",
    "rxaui",
    "stype",
    "code",
    "atui",
    "satui",
    "atn",
    "sab",
    "atv",
    "suppress",
    "cvf",
    "source_release_date",
    "loaded_at"
from {{ source('pharmacyos', 'rxnorm_attributes') }}
