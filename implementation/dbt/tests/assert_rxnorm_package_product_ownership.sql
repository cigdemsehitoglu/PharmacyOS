-- A package-level FDA/RxNorm assertion must point to the same product
-- that owns the referenced FDA package. Independent foreign-key checks do
-- not catch a crosswalk row that points to two valid but unrelated parents.

select
    cw.crosswalk_id,
    cw.package_id,
    cw.product_id as crosswalk_product_id,
    package.product_id as package_product_id
from {{ ref('stg_public__rxnorm_fda_package_crosswalk') }} as cw
inner join {{ ref('stg_public__product_packages') }} as package
    on cw.package_id = package.package_id
where cw.product_id is distinct from package.product_id
