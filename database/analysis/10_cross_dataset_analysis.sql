
-- ============================================================
-- Cross Dataset Analysis
-- Pharmaceutical Data Intelligence and Analytics Platform
-- ============================================================

-- 1. FDA products with ingredient information
SELECT
    COUNT(DISTINCT p.product_id) AS products_with_ingredients
FROM products p
JOIN drug_ingredients di
    ON p.product_id = di.product_id;


-- 2. FDA products linked to DailyMed labels
SELECT
    COUNT(DISTINCT p.product_id) AS products_with_dailymed_labels
FROM products p
JOIN dailymed_label_products dlp
    ON p.product_id = dlp.product_id
JOIN dailymed_labels dl
    ON dlp.set_id = dl.set_id;


-- 3. DailyMed label coverage
SELECT
    COUNT(DISTINCT dlp.product_id) AS linked_products,
    ROUND(
        COUNT(DISTINCT dlp.product_id) * 100.0 /
        NULLIF((SELECT COUNT(*) FROM products), 0),
        2
    ) AS product_coverage_percentage
FROM dailymed_label_products dlp
JOIN dailymed_labels dl
    ON dlp.set_id = dl.set_id
JOIN products p
    ON dlp.product_id = p.product_id;


-- 4. Products with both ingredients and DailyMed labels
SELECT
    COUNT(DISTINCT p.product_id) AS products_with_both
FROM products p
WHERE EXISTS (
    SELECT 1
    FROM drug_ingredients di
    WHERE di.product_id = p.product_id
)
AND EXISTS (
    SELECT 1
    FROM dailymed_label_products dlp
    JOIN dailymed_labels dl
        ON dl.set_id = dlp.set_id
    WHERE dlp.product_id = p.product_id
);


-- 5. Ingredient coverage by product
SELECT
    CASE
        WHEN EXISTS (
            SELECT 1
            FROM drug_ingredients di
            WHERE di.product_id = p.product_id
        ) THEN 'With ingredients'
        ELSE 'Without ingredients'
    END AS ingredient_status,
    COUNT(*) AS product_count
FROM products p
GROUP BY ingredient_status
ORDER BY product_count DESC;


-- 6. Package coverage by product
SELECT
    CASE
        WHEN EXISTS (
            SELECT 1
            FROM product_packages pp
            WHERE pp.product_id = p.product_id
        ) THEN 'With packages'
        ELSE 'Without packages'
    END AS package_status,
    COUNT(*) AS product_count
FROM products p
GROUP BY package_status
ORDER BY product_count DESC;


-- 7. Dataset record summary
SELECT 'FDA Products' AS dataset, COUNT(*) AS record_count
FROM products

UNION ALL

SELECT 'Drug Ingredients', COUNT(*)
FROM drug_ingredients

UNION ALL

SELECT 'Product Packages', COUNT(*)
FROM product_packages

UNION ALL

SELECT 'DailyMed Labels', COUNT(*)
FROM dailymed_labels

UNION ALL

SELECT 'DailyMed Label Products', COUNT(*)
FROM dailymed_label_products

UNION ALL

SELECT 'NPPES Providers', COUNT(*)
FROM nppes_providers

UNION ALL

SELECT 'NPPES Provider Taxonomies', COUNT(*)
FROM nppes_provider_taxonomies;
