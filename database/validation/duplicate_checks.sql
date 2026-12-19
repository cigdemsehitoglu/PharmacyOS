
-- PharmacyOS
-- Phase 2: Data Validation & Quality
-- File: database/validation/duplicate_checks.sql
-- Read-only duplicate analysis.

-- CHECK 1: Duplicate NDC numbers
SELECT
    'DUPLICATE_NDC' AS check_name,
    ndc AS duplicate_value,
    COUNT(*) AS record_count
FROM products
WHERE ndc IS NOT NULL
GROUP BY ndc
HAVING COUNT(*) > 1;


-- CHECK 2: Duplicate package NDC numbers
SELECT
    'DUPLICATE_PACKAGE_NDC' AS check_name,
    package_ndc AS duplicate_value,
    COUNT(*) AS record_count
FROM product_packages
WHERE package_ndc IS NOT NULL
GROUP BY package_ndc
HAVING COUNT(*) > 1;


-- CHECK 3: Duplicate product names
-- Review candidates only; identical names are not necessarily errors.
SELECT
    'REPEATED_PRODUCT_NAME' AS check_name,
    LOWER(TRIM(product_name)) AS duplicate_value,
    COUNT(*) AS record_count
FROM products
WHERE product_name IS NOT NULL
GROUP BY LOWER(TRIM(product_name))
HAVING COUNT(*) > 1
ORDER BY record_count DESC
LIMIT 100;


-- CHECK 4: Duplicate ingredient relationships
SELECT
    'DUPLICATE_INGREDIENT_RELATIONSHIP' AS check_name,
    product_id,
    LOWER(TRIM(ingredient_name)) AS ingredient_name,
    COALESCE(LOWER(TRIM(strength)), '<NULL>') AS strength,
    COUNT(*) AS record_count
FROM drug_ingredients
GROUP BY
    product_id,
    LOWER(TRIM(ingredient_name)),
    COALESCE(LOWER(TRIM(strength)), '<NULL>')
HAVING COUNT(*) > 1
ORDER BY record_count DESC;


-- CHECK 5: Duplicate NPI numbers
SELECT
    'DUPLICATE_NPI' AS check_name,
    npi AS duplicate_value,
    COUNT(*) AS record_count
FROM nppes_providers
GROUP BY npi
HAVING COUNT(*) > 1;


-- CHECK 6: Duplicate product-lot combinations
SELECT
    'DUPLICATE_PRODUCT_LOT' AS check_name,
    product_id,
    lot_number,
    COUNT(*) AS record_count
FROM stock_lots
GROUP BY product_id, lot_number
HAVING COUNT(*) > 1;


-- CHECK 7: Duplicate sales numbers
SELECT
    'DUPLICATE_SALE_NUMBER' AS check_name,
    sale_number AS duplicate_value,
    COUNT(*) AS record_count
FROM sales
WHERE sale_number IS NOT NULL
GROUP BY sale_number
HAVING COUNT(*) > 1;
