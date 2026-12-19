select "npi", "taxonomy_code"
from {{ ref('stg_public__nppes_provider_taxonomies') }}
group by "npi", "taxonomy_code"
having count(*) > 1
