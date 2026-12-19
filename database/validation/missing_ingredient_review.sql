
-- PharmacyOS
-- Phase 2: Missing Ingredient Review
-- File: database/validation/missing_ingredient_review.sql
-- Read-only investigation.

-- CHECK 1: Missing ingredients by dosage form

SELECT
    dosage_form,
    COUNT(*) AS missing_ingredient_products
FROM products p
WHERE NOT EXISTS (
    SELECT 1
    FROM drug_ingredients di
    WHERE di.product_id = p.product_id
)
GROUP BY dosage_form
ORDER BY missing_ingredient_products DESC;


-- CHECK 2: Missing ingredients in non-KIT products

SELECT
    product_id,
    ndc,
    product_name,
    product_type,
    dosage_form
FROM products p
WHERE dosage_form <> 'KIT'
  AND NOT EXISTS (
      SELECT 1
      FROM drug_ingredients di
      WHERE di.product_id = p.product_id
  )
ORDER BY product_type, product_name
LIMIT 100;


-- CHECK 3: Missing ingredients by product type and dosage form

SELECT
    product_type,
    dosage_form,
    COUNT(*) AS missing_count
FROM products p
WHERE NOT EXISTS (
    SELECT 1
    FROM drug_ingredients di
    WHERE di.product_id = p.product_id
)
GROUP BY product_type, dosage_form
ORDER BY product_type, missing_count DESC;


-- CHECK 4: Missing ingredient products with DailyMed label links

SELECT
    COUNT(DISTINCT p.product_id) AS missing_ingredient_products,
    COUNT(DISTINCT CASE
        WHEN dlp.product_id IS NOT NULL THEN p.product_id
    END) AS products_with_dailymed_label,
    COUNT(DISTINCT CASE
        WHEN dlp.product_id IS NULL THEN p.product_id
    END) AS products_without_dailymed_label
FROM products p
LEFT JOIN dailymed_label_products dlp
    ON dlp.product_id = p.product_id
WHERE NOT EXISTS (
    SELECT 1
    FROM drug_ingredients di
    WHERE di.product_id = p.product_id
);
