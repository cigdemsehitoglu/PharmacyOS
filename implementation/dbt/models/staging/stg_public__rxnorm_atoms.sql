{{ config(materialized='view', schema='staging') }}

select
    "rxaui",
    "rxcui",
    "lat",
    "ts",
    "lui",
    "stt",
    "sui",
    "ispref",
    "saui",
    "scui",
    "sdui",
    "sab",
    "tty",
    "code",
    "str",
    "srl",
    "suppress",
    "cvf",
    "source_release_date",
    "loaded_at"
from {{ source('pharmacyos', 'rxnorm_atoms') }}
