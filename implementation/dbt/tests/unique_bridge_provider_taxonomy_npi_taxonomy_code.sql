select
    npi,
    taxonomy_code,
    count(*) as duplicate_count
from {{ ref('bridge_provider_taxonomy') }}
group by
    npi,
    taxonomy_code
having count(*) > 1
