
-- PharmacyOS
-- Phase 2: Product-Ingredient Relationship Validation
-- File: database/validation/product_ingredient_checks.sql
-- Read-only validation.

-- CHECK 1: Overall product-ingredient coverage

SELECT
    COUNT(*) AS total_products,
    COUNT(*) FILTER (
        WHERE ingredient_count > 0
    ) AS products_with_ingredients,
    COUNT(*) FILTER (
        WHERE ingredient_count = 0
    ) AS products_without_ingredients,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE ingredient_count > 0
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS ingredient_coverage_percentage
FROM (
    SELECT
        p.product_id,
        COUNT(di.ingredient_id) AS ingredient_count
    FROM products p
    LEFT JOIN drug_ingredients di
        ON p.product_id = di.product_id
    GROUP BY p.product_id
) product_summary;


-- CHECK 2: Products without ingredient records

SELECT
    p.product_id,
    p.ndc,
    p.product_name,
    p.product_type,
    p.dosage_form,
    'NO INGREDIENT RECORD' AS validation_status
FROM products p
LEFT JOIN drug_ingredients di
    ON p.product_id = di.product_id
WHERE di.ingredient_id IS NULL
ORDER BY p.product_id
LIMIT 100;


-- CHECK 3: Products with multiple ingredients

SELECT
    p.product_id,
    p.product_name,
    COUNT(di.ingredient_id) AS ingredient_count
FROM products p
JOIN drug_ingredients di
    ON p.product_id = di.product_id
GROUP BY p.product_id, p.product_name
HAVING COUNT(di.ingredient_id) > 1
ORDER BY ingredient_count DESC
LIMIT 100;


-- CHECK 4: Ingredient relationship distribution

SELECT
    ingredient_count,
    COUNT(*) AS product_count
FROM (
    SELECT
        p.product_id,
        COUNT(di.ingredient_id) AS ingredient_count
    FROM products p
    LEFT JOIN drug_ingredients di
        ON p.product_id = di.product_id
    GROUP BY p.product_id
) product_summary
GROUP BY ingredient_count
ORDER BY ingredient_count;


-- CHECK 5: Ingredient records without matching products

SELECT
    COUNT(*) AS orphan_ingredient_records
FROM drug_ingredients di
LEFT JOIN products p
    ON di.product_id = p.product_id
WHERE p.product_id IS NULL;
