{{ config(materialized='view', schema='staging') }}

select
    "membership_id",
    "query_rxcui",
    "member_rxcui",
    "member_name",
    "member_tty",
    "class_type",
    "class_id",
    "class_name",
    "class_url",
    "rela",
    "rela_source",
    "source_version",
    "version_status",
    "sample_scope",
    "retrieved_at"
from {{ source('pharmacyos', 'rxclass_memberships') }}
