{{ config(materialized='view', schema='staging') }}

select
    "provider_id",
    "npi",
    "entity_type",
    "organization_name",
    "last_name",
    "first_name",
    "middle_name",
    "credential",
    "address_line_1",
    "address_line_2",
    "city",
    "state",
    "postal_code",
    "country_code",
    "telephone",
    "taxonomy_code",
    "is_primary_taxonomy",
    "deactivation_date",
    "reactivation_date",
    "last_update_date",
    "created_at",
    "updated_at"
from {{ source('pharmacyos', 'nppes_providers') }}
