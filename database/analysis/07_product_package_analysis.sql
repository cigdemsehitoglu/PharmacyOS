
-- ============================================================
-- Product Package Analysis
-- Pharmaceutical Data Intelligence and Analytics Platform
-- ============================================================

-- 1. Total package records
SELECT
    COUNT(*) AS total_package_records
FROM product_packages;


-- 2. Unique package NDCs
SELECT
    COUNT(DISTINCT package_ndc) AS unique_package_ndcs
FROM product_packages
WHERE package_ndc IS NOT NULL;


-- 3. Products with package records
SELECT
    COUNT(DISTINCT product_id) AS products_with_packages
FROM product_packages;


-- 4. Products without package records
SELECT
    COUNT(*) AS products_without_packages
FROM products p
WHERE NOT EXISTS (
    SELECT 1
    FROM product_packages pp
    WHERE pp.product_id = p.product_id
);


-- 5. Products with the highest number of packages
SELECT
    product_id,
    COUNT(*) AS package_count
FROM product_packages
GROUP BY product_id
ORDER BY package_count DESC
LIMIT 20;


-- 6. Package records per product
SELECT
    ROUND(AVG(package_count), 2) AS average_packages_per_product,
    MAX(package_count) AS maximum_packages_per_product
FROM (
    SELECT
        product_id,
        COUNT(*) AS package_count
    FROM product_packages
    GROUP BY product_id
) package_summary;


-- 7. Package NDC duplicate check
SELECT
    package_ndc,
    COUNT(*) AS duplicate_count
FROM product_packages
WHERE package_ndc IS NOT NULL
GROUP BY package_ndc
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC
LIMIT 20;
