
-- PharmacyOS
-- Phase 2: Final Data Validation Summary
-- Read-only validation report

-- 1. Total records by table
SELECT 'products' AS table_name, COUNT(*) AS total_records FROM products
UNION ALL
SELECT 'drug_ingredients', COUNT(*) FROM drug_ingredients
UNION ALL
SELECT 'product_packages', COUNT(*) FROM product_packages
UNION ALL
SELECT 'dailymed_labels', COUNT(*) FROM dailymed_labels
UNION ALL
SELECT 'dailymed_label_products', COUNT(*) FROM dailymed_label_products
UNION ALL
SELECT 'nppes_providers', COUNT(*) FROM nppes_providers
UNION ALL
SELECT 'nppes_provider_taxonomies', COUNT(*) FROM nppes_provider_taxonomies
UNION ALL
SELECT 'suppliers', COUNT(*) FROM suppliers
UNION ALL
SELECT 'stock_lots', COUNT(*) FROM stock_lots
UNION ALL
SELECT 'sales', COUNT(*) FROM sales
UNION ALL
SELECT 'sale_items', COUNT(*) FROM sale_items
UNION ALL
SELECT 'inventory_movements', COUNT(*) FROM inventory_movements
ORDER BY table_name;


-- 2. Product ingredient coverage
SELECT
    COUNT(*) AS total_products,
    COUNT(*) FILTER (
        WHERE EXISTS (
            SELECT 1
            FROM drug_ingredients di
            WHERE di.product_id = p.product_id
        )
    ) AS products_with_ingredients,
    COUNT(*) FILTER (
        WHERE NOT EXISTS (
            SELECT 1
            FROM drug_ingredients di
            WHERE di.product_id = p.product_id
        )
    ) AS products_without_ingredients,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE EXISTS (
                SELECT 1
                FROM drug_ingredients di
                WHERE di.product_id = p.product_id
            )
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS ingredient_coverage_percentage
FROM products p;


-- 3. Orphan ingredient records
SELECT COUNT(*) AS orphan_ingredient_records
FROM drug_ingredients di
LEFT JOIN products p
    ON p.product_id = di.product_id
WHERE p.product_id IS NULL;


-- 4. Duplicate product NDC values
SELECT COUNT(*) AS duplicate_ndc_groups
FROM (
    SELECT ndc
    FROM products
    GROUP BY ndc
    HAVING COUNT(*) > 1
) duplicates;


-- 5. Duplicate package NDC values
SELECT COUNT(*) AS duplicate_package_ndc_groups
FROM (
    SELECT package_ndc
    FROM product_packages
    GROUP BY package_ndc
    HAVING COUNT(*) > 1
) duplicates;


-- 6. Missing critical product fields
SELECT
    COUNT(*) FILTER (WHERE ndc IS NULL) AS missing_ndc,
    COUNT(*) FILTER (WHERE product_name IS NULL) AS missing_product_name,
    COUNT(*) FILTER (WHERE manufacturer IS NULL) AS missing_manufacturer,
    COUNT(*) FILTER (WHERE generic_name IS NULL) AS missing_generic_name,
    COUNT(*) FILTER (WHERE brand_name IS NULL) AS missing_brand_name,
    COUNT(*) FILTER (WHERE strength IS NULL) AS missing_product_strength
FROM products;


-- 7. DailyMed relationship integrity
SELECT COUNT(*) AS orphan_dailymed_product_links
FROM dailymed_label_products dlp
LEFT JOIN dailymed_labels dl
    ON dl.set_id = dlp.set_id
LEFT JOIN products p
    ON p.product_id = dlp.product_id
WHERE dl.set_id IS NULL
   OR p.product_id IS NULL;


-- 8. Operational table status
SELECT 'suppliers' AS table_name, COUNT(*) AS total_records FROM suppliers
UNION ALL
SELECT 'stock_lots', COUNT(*) FROM stock_lots
UNION ALL
SELECT 'sales', COUNT(*) FROM sales
UNION ALL
SELECT 'sale_items', COUNT(*) FROM sale_items
UNION ALL
SELECT 'inventory_movements', COUNT(*) FROM inventory_movements
ORDER BY table_name;
