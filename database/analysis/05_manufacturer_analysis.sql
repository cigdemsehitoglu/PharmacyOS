
-- ============================================================
-- Manufacturer Analysis
-- Pharmaceutical Data Intelligence and Analytics Platform
-- ============================================================

-- 1. Total manufacturers
SELECT
    COUNT(DISTINCT manufacturer) AS unique_manufacturers
FROM products
WHERE manufacturer IS NOT NULL;


-- 2. Manufacturer product distribution
SELECT
    manufacturer,
    COUNT(*) AS product_count
FROM products
WHERE manufacturer IS NOT NULL
GROUP BY manufacturer
ORDER BY product_count DESC;


-- 3. Top 20 manufacturers
SELECT
    manufacturer,
    COUNT(*) AS product_count
FROM products
WHERE manufacturer IS NOT NULL
GROUP BY manufacturer
ORDER BY product_count DESC
LIMIT 20;


-- 4. Products without manufacturer information
SELECT
    COUNT(*) AS missing_manufacturer_count
FROM products
WHERE manufacturer IS NULL;


-- 5. Manufacturer portfolio diversity
SELECT
    manufacturer,
    COUNT(DISTINCT dosage_form) AS dosage_form_diversity,
    COUNT(*) AS product_count
FROM products
WHERE manufacturer IS NOT NULL
GROUP BY manufacturer
ORDER BY dosage_form_diversity DESC, product_count DESC
LIMIT 20;
