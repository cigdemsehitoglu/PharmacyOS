
-- PharmacyOS | Phase 2 | Table Counts
-- Read-only data inventory report

SELECT 'products' AS table_name, COUNT(*) AS row_count FROM products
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
