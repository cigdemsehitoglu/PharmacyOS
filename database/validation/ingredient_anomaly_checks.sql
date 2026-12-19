
-- PharmacyOS
-- Phase 2: Ingredient Anomaly Investigation
-- File: database/validation/ingredient_anomaly_checks.sql
-- Read-only investigation.

-- CHECK 1: Products without ingredients by product type and dosage form

SELECT
    product_type,
    dosage_form,
    COUNT(*) AS products_without_ingredients
FROM products p
WHERE NOT EXISTS (
    SELECT 1
    FROM drug_ingredients di
    WHERE di.product_id = p.product_id
)
GROUP BY product_type, dosage_form
ORDER BY products_without_ingredients DESC;


-- CHECK 2: Products with unusually high ingredient counts

SELECT
    p.product_id,
    p.ndc,
    p.product_name,
    p.product_type,
    p.dosage_form,
    COUNT(di.ingredient_id) AS ingredient_count
FROM products p
JOIN drug_ingredients di
    ON di.product_id = p.product_id
GROUP BY
    p.product_id,
    p.ndc,
    p.product_name,
    p.product_type,
    p.dosage_form
HAVING COUNT(di.ingredient_id) > 10
ORDER BY ingredient_count DESC, p.product_id
LIMIT 100;


-- CHECK 3: High ingredient count distribution by product type

SELECT
    p.product_type,
    COUNT(*) AS products_with_more_than_10_ingredients,
    MAX(ingredient_counts.ingredient_count) AS maximum_ingredient_count
FROM products p
JOIN (
    SELECT
        product_id,
        COUNT(*) AS ingredient_count
    FROM drug_ingredients
    GROUP BY product_id
    HAVING COUNT(*) > 10
) ingredient_counts
    ON ingredient_counts.product_id = p.product_id
GROUP BY p.product_type
ORDER BY products_with_more_than_10_ingredients DESC;


-- CHECK 4: Overall high ingredient count summary

SELECT
    COUNT(*) AS products_with_more_than_10_ingredients,
    MAX(ingredient_count) AS maximum_ingredient_count,
    ROUND(AVG(ingredient_count), 2) AS average_ingredient_count
FROM (
    SELECT
        product_id,
        COUNT(*) AS ingredient_count
    FROM drug_ingredients
    GROUP BY product_id
    HAVING COUNT(*) > 10
) high_ingredient_products;
