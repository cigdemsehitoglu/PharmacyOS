select "set_id", "product_id"
from {{ ref('stg_public__dailymed_label_products') }}
group by "set_id", "product_id"
having count(*) > 1
