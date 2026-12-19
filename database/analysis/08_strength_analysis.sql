
-- ============================================================
-- Strength Analysis
-- Pharmaceutical Data Intelligence and Analytics Platform
-- ============================================================

-- 1. Total ingredient records
SELECT
    COUNT(*) AS total_ingredient_records
FROM drug_ingredients;


-- 2. Records with and without strength
SELECT
    COUNT(*) AS total_records,
    COUNT(strength) AS records_with_strength,
    COUNT(*) - COUNT(strength) AS records_without_strength
FROM drug_ingredients;


-- 3. Strength availability percentage
SELECT
    ROUND(
        COUNT(strength) * 100.0 / NULLIF(COUNT(*), 0),
        2
    ) AS strength_availability_percentage
FROM drug_ingredients;


-- 4. Most common strength values
SELECT
    strength,
    COUNT(*) AS record_count
FROM drug_ingredients
WHERE strength IS NOT NULL
GROUP BY strength
ORDER BY record_count DESC
LIMIT 20;


-- 5. Products with the highest number of distinct strengths
SELECT
    product_id,
    COUNT(DISTINCT strength) AS distinct_strength_count
FROM drug_ingredients
WHERE strength IS NOT NULL
GROUP BY product_id
ORDER BY distinct_strength_count DESC
LIMIT 20;


-- 6. Products without ingredient strength information
SELECT
    COUNT(DISTINCT product_id) AS products_without_strength
FROM drug_ingredients
WHERE strength IS NULL;


-- 7. Strength distribution by ingredient
SELECT
    ingredient_name,
    COUNT(DISTINCT strength) AS distinct_strength_count,
    COUNT(*) AS ingredient_record_count
FROM drug_ingredients
WHERE ingredient_name IS NOT NULL
GROUP BY ingredient_name
ORDER BY distinct_strength_count DESC, ingredient_record_count DESC
LIMIT 20;
