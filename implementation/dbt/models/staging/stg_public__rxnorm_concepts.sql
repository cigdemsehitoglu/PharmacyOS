{{ config(materialized='view', schema='staging') }}

select
    "rxcui",
    "source_release_date",
    "release_label",
    "atom_count",
    "loaded_at"
from {{ source('pharmacyos', 'rxnorm_concepts') }}
