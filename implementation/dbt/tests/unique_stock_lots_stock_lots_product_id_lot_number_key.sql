select "product_id", "lot_number"
from {{ ref('stg_public__stock_lots') }}
group by "product_id", "lot_number"
having count(*) > 1
