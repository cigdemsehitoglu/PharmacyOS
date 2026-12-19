
-- ============================================================
-- Active Ingredient Analysis
-- Pharmaceutical Data Intelligence and Analytics Platform
-- ============================================================

-- 1. Total ingredient records
SELECT
    COUNT(*) AS total_ingredient_records
FROM drug_ingredients;


-- 2. Unique active ingredients
SELECT
    COUNT(DISTINCT ingredient_name) AS unique_ingredient_count
FROM drug_ingredients
WHERE ingredient_name IS NOT NULL;


-- 3. Most frequently used ingredients
SELECT
    ingredient_name,
    COUNT(*) AS record_count
FROM drug_ingredients
WHERE ingredient_name IS NOT NULL
GROUP BY ingredient_name
ORDER BY record_count DESC
LIMIT 20;


-- 4. Products with the highest number of ingredients
SELECT
    product_id,
    COUNT(*) AS ingredient_count
FROM drug_ingredients
GROUP BY product_id
ORDER BY ingredient_count DESC
LIMIT 20;


-- 5. Ingredient strength availability
SELECT
    COUNT(*) AS total_records,
    COUNT(strength) AS records_with_strength,
    COUNT(*) - COUNT(strength) AS records_without_strength
FROM drug_ingredients;
