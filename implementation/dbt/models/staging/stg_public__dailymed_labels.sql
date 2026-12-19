{{ config(materialized='view', schema='staging') }}

select
    "set_id",
    "document_id",
    "title",
    "published_date",
    "manufacturer",
    "category",
    "source_filename",
    "loaded_at"
from {{ source('pharmacyos', 'dailymed_labels') }}
