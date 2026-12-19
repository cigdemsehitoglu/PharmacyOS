{{ config(materialized='view', schema='staging') }}

select
    "class_type",
    "class_id",
    "class_name",
    "class_url",
    "source_endpoint",
    "retrieved_at"
from {{ source('pharmacyos', 'rxclass_classes') }}
