
-- ============================================================
-- Dosage Form Analysis
-- Pharmaceutical Data Intelligence and Analytics Platform
-- ============================================================

-- 1. Total dosage form records
SELECT
    COUNT(*) AS total_products
FROM products;


-- 2. Unique dosage forms
SELECT
    COUNT(DISTINCT dosage_form) AS unique_dosage_forms
FROM products
WHERE dosage_form IS NOT NULL;


-- 3. Dosage form distribution
SELECT
    dosage_form,
    COUNT(*) AS product_count
FROM products
GROUP BY dosage_form
ORDER BY product_count DESC;


-- 4. Missing dosage form records
SELECT
    COUNT(*) AS missing_dosage_form_count
FROM products
WHERE dosage_form IS NULL;


-- 5. Dosage form percentage distribution
SELECT
    dosage_form,
    COUNT(*) AS product_count,
    ROUND(
        COUNT(*) * 100.0 / NULLIF((SELECT COUNT(*) FROM products), 0),
        2
    ) AS percentage
FROM products
GROUP BY dosage_form
ORDER BY product_count DESC;
