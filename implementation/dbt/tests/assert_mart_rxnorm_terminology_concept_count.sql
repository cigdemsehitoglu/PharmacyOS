with mart_count as (
    select count(*)::bigint as row_count
    from {{ ref('mart_rxnorm_terminology') }}
),
source_count as (
    select count(*)::bigint as row_count
    from {{ ref('dim_rxnorm_concept') }}
)
select
    mart_count.row_count as mart_row_count,
    source_count.row_count as source_row_count
from mart_count
cross join source_count
where mart_count.row_count <> source_count.row_count
