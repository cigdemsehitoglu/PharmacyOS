{{ config(materialized='view', schema='core') }}

select
    set_id,
    document_id,
    title,
    published_date,
    manufacturer,
    category,
    source_filename,
    loaded_at
from {{ ref('stg_public__dailymed_labels') }}
