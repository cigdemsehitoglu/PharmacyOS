select "query_rxcui", "member_rxcui", "class_type", "class_id", "rela", "rela_source"
from {{ ref('stg_public__rxclass_memberships') }}
group by "query_rxcui", "member_rxcui", "class_type", "class_id", "rela", "rela_source"
having count(*) > 1
