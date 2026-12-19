-- =====
-- ============================================================
-- Product Portfolio Analysis
-- Pharmaceutical Data Intelligence and Analytics Platform
-- ============================================================

-- 1. Total number of products
SELECT
    COUNT(*) AS total_products
FROM products;


-- 2. Unique NDC count
SELECT
    COUNT(DISTINCT ndc) AS unique_ndc_count
FROM products
WHERE ndc IS NOT NULL;


-- 3. Product type distribution
SELECT
    product_type,
    COUNT(*) AS product_count
FROM products
GROUP BY product_type
ORDER BY product_count DESC;


-- 4. Dosage form distribution
SELECT
    dosage_form,
    COUNT(*) AS product_count
FROM products
GROUP BY dosage_form
ORDER BY product_count DESC;


-- 5. Top 20 manufacturers
SELECT
    manufacturer,
    COUNT(*) AS product_count
FROM products
GROUP BY manufacturer
ORDER BY product_count DESC
LIMIT 20;
