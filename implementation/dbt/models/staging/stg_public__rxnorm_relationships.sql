{{ config(materialized='view', schema='staging') }}

select
    "relationship_id",
    "source_row_hash",
    "rxcui1",
    "rxaui1",
    "stype1",
    "rel",
    "rxcui2",
    "rxaui2",
    "stype2",
    "rela",
    "rui",
    "srui",
    "sab",
    "sl",
    "dir",
    "rg",
    "suppress",
    "cvf",
    "source_release_date",
    "loaded_at"
from {{ source('pharmacyos', 'rxnorm_relationships') }}
