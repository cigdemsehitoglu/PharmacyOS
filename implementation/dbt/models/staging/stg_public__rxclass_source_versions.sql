{{ config(materialized='view', schema='staging') }}

select
    "rela_source",
    "source_version",
    "version_status",
    "retrieved_at"
from {{ source('pharmacyos', 'rxclass_source_versions') }}
