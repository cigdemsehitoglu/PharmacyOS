select "package_id", "ndc_assertion_id"
from {{ ref('stg_public__rxnorm_fda_package_crosswalk') }}
group by "package_id", "ndc_assertion_id"
having count(*) > 1
