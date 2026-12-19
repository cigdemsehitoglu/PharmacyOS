select "product_id", "ingredient_name", "strength"
from {{ ref('stg_public__drug_ingredients') }}
group by "product_id", "ingredient_name", "strength"
having count(*) > 1
