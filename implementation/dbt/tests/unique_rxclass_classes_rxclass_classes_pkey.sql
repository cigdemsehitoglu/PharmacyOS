select "class_type", "class_id"
from {{ ref('stg_public__rxclass_classes') }}
group by "class_type", "class_id"
having count(*) > 1
