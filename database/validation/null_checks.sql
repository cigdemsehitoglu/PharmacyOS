
-- PharmacyOS
-- Phase 2: Data Validation & Quality
-- File: database/validation/null_checks.sql
-- Read-only NULL and missing-value analysis.

SELECT
    'products' AS table_name,
    'product_id' AS column_name,
    COUNT(*) FILTER (WHERE product_id IS NULL) AS null_count,
    COUNT(*) AS total_records,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE product_id IS NULL)
        / NULLIF(COUNT(*), 0), 2
    ) AS null_percentage
FROM products

UNION ALL

SELECT
    'products', 'ndc',
    COUNT(*) FILTER (WHERE ndc IS NULL),
    COUNT(*),
    ROUND(100.0 * COUNT(*) FILTER (WHERE ndc IS NULL)
        / NULLIF(COUNT(*), 0), 2)
FROM products

UNION ALL

SELECT
    'products', 'product_name',
    COUNT(*) FILTER (WHERE product_name IS NULL),
    COUNT(*),
    ROUND(100.0 * COUNT(*) FILTER (WHERE product_name IS NULL)
        / NULLIF(COUNT(*), 0), 2)
FROM products

UNION ALL

SELECT
    'products', 'brand_name',
    COUNT(*) FILTER (WHERE brand_name IS NULL),
    COUNT(*),
    ROUND(100.0 * COUNT(*) FILTER (WHERE brand_name IS NULL)
        / NULLIF(COUNT(*), 0), 2)
FROM products

UNION ALL

SELECT
    'products', 'generic_name',
    COUNT(*) FILTER (WHERE generic_name IS NULL),
    COUNT(*),
    ROUND(100.0 * COUNT(*) FILTER (WHERE generic_name IS NULL)
        / NULLIF(COUNT(*), 0), 2)
FROM products

UNION ALL

SELECT
    'products', 'dosage_form',
    COUNT(*) FILTER (WHERE dosage_form IS NULL),
    COUNT(*),
    ROUND(100.0 * COUNT(*) FILTER (WHERE dosage_form IS NULL)
        / NULLIF(COUNT(*), 0), 2)
FROM products

UNION ALL

SELECT
    'products', 'strength',
    COUNT(*) FILTER (WHERE strength IS NULL),
    COUNT(*),
    ROUND(100.0 * COUNT(*) FILTER (WHERE strength IS NULL)
        / NULLIF(COUNT(*), 0), 2)
FROM products

UNION ALL

SELECT
    'products', 'manufacturer',
    COUNT(*) FILTER (WHERE manufacturer IS NULL),
    COUNT(*),
    ROUND(100.0 * COUNT(*) FILTER (WHERE manufacturer IS NULL)
        / NULLIF(COUNT(*), 0), 2)
FROM products

UNION ALL

SELECT
    'drug_ingredients', 'ingredient_name',
    COUNT(*) FILTER (WHERE ingredient_name IS NULL),
    COUNT(*),
    ROUND(100.0 * COUNT(*) FILTER (WHERE ingredient_name IS NULL)
        / NULLIF(COUNT(*), 0), 2)
FROM drug_ingredients

UNION ALL

SELECT
    'drug_ingredients', 'strength',
    COUNT(*) FILTER (WHERE strength IS NULL),
    COUNT(*),
    ROUND(100.0 * COUNT(*) FILTER (WHERE strength IS NULL)
        / NULLIF(COUNT(*), 0), 2)
FROM drug_ingredients

UNION ALL

SELECT
    'product_packages', 'package_ndc',
    COUNT(*) FILTER (WHERE package_ndc IS NULL),
    COUNT(*),
    ROUND(100.0 * COUNT(*) FILTER (WHERE package_ndc IS NULL)
        / NULLIF(COUNT(*), 0), 2)
FROM product_packages

ORDER BY table_name, column_name;
