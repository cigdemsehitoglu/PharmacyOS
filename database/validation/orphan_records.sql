
-- ============================================================
-- PharmacyOS
-- Phase 2: Data Validation & Quality
-- File: orphan_records.sql
-- Purpose: Detect orphan records across all foreign key relations.
-- Read-only: Does not modify database records.
-- ============================================================

-- 1. DailyMed label products -> Products
SELECT
    'dailymed_label_products -> products' AS relationship,
    COUNT(*) AS orphan_count
FROM dailymed_label_products dlp
LEFT JOIN products p ON dlp.product_id = p.product_id
WHERE p.product_id IS NULL

UNION ALL

-- 2. DailyMed label products -> DailyMed labels
SELECT
    'dailymed_label_products -> dailymed_labels',
    COUNT(*)
FROM dailymed_label_products dlp
LEFT JOIN dailymed_labels dl ON dlp.set_id = dl.set_id
WHERE dl.set_id IS NULL

UNION ALL

-- 3. Drug ingredients -> Products
SELECT
    'drug_ingredients -> products',
    COUNT(*)
FROM drug_ingredients di
LEFT JOIN products p ON di.product_id = p.product_id
WHERE p.product_id IS NULL

UNION ALL

-- 4. Product packages -> Products
SELECT
    'product_packages -> products',
    COUNT(*)
FROM product_packages pp
LEFT JOIN products p ON pp.product_id = p.product_id
WHERE p.product_id IS NULL

UNION ALL

-- 5. NPPES provider taxonomies -> NPPES providers
SELECT
    'nppes_provider_taxonomies -> nppes_providers',
    COUNT(*)
FROM nppes_provider_taxonomies npt
LEFT JOIN nppes_providers np ON npt.npi = np.npi
WHERE np.npi IS NULL

UNION ALL

-- 6. Stock lots -> Products
SELECT
    'stock_lots -> products',
    COUNT(*)
FROM stock_lots sl
LEFT JOIN products p ON sl.product_id = p.product_id
WHERE p.product_id IS NULL

UNION ALL

-- 7. Stock lots -> Suppliers
SELECT
    'stock_lots -> suppliers',
    COUNT(*)
FROM stock_lots sl
LEFT JOIN suppliers s ON sl.supplier_id = s.supplier_id
WHERE sl.supplier_id IS NOT NULL
  AND s.supplier_id IS NULL

UNION ALL

-- 8. Sale items -> Sales
SELECT
    'sale_items -> sales',
    COUNT(*)
FROM sale_items si
LEFT JOIN sales s ON si.sale_id = s.sale_id
WHERE s.sale_id IS NULL

UNION ALL

-- 9. Sale items -> Products
SELECT
    'sale_items -> products',
    COUNT(*)
FROM sale_items si
LEFT JOIN products p ON si.product_id = p.product_id
WHERE p.product_id IS NULL

UNION ALL

-- 10. Sale items -> Stock lots
SELECT
    'sale_items -> stock_lots',
    COUNT(*)
FROM sale_items si
LEFT JOIN stock_lots sl ON si.lot_id = sl.lot_id
WHERE si.lot_id IS NOT NULL
  AND sl.lot_id IS NULL

UNION ALL

-- 11. Inventory movements -> Products
SELECT
    'inventory_movements -> products',
    COUNT(*)
FROM inventory_movements im
LEFT JOIN products p ON im.product_id = p.product_id
WHERE p.product_id IS NULL

UNION ALL

-- 12. Inventory movements -> Stock lots
SELECT
    'inventory_movements -> stock_lots',
    COUNT(*)
FROM inventory_movements im
LEFT JOIN stock_lots sl ON im.lot_id = sl.lot_id
WHERE im.lot_id IS NOT NULL
  AND sl.lot_id IS NULL

UNION ALL

-- 13. Inventory movements -> Sales
SELECT
    'inventory_movements -> sales',
    COUNT(*)
FROM inventory_movements im
LEFT JOIN sales s ON im.sale_id = s.sale_id
WHERE im.sale_id IS NOT NULL
  AND s.sale_id IS NULL

ORDER BY relationship;


-- ============================================================
-- SUMMARY: Overall orphan record count
-- ============================================================

SELECT SUM(orphan_count) AS total_orphan_records
FROM (
    SELECT COUNT(*) AS orphan_count
    FROM dailymed_label_products dlp
    LEFT JOIN products p ON dlp.product_id = p.product_id
    WHERE p.product_id IS NULL

    UNION ALL

    SELECT COUNT(*)
    FROM dailymed_label_products dlp
    LEFT JOIN dailymed_labels dl ON dlp.set_id = dl.set_id
    WHERE dl.set_id IS NULL

    UNION ALL

    SELECT COUNT(*)
    FROM drug_ingredients di
    LEFT JOIN products p ON di.product_id = p.product_id
    WHERE p.product_id IS NULL

    UNION ALL

    SELECT COUNT(*)
    FROM product_packages pp
    LEFT JOIN products p ON pp.product_id = p.product_id
    WHERE p.product_id IS NULL

    UNION ALL

    SELECT COUNT(*)
    FROM nppes_provider_taxonomies npt
    LEFT JOIN nppes_providers np ON npt.npi = np.npi
    WHERE np.npi IS NULL

    UNION ALL

    SELECT COUNT(*)
    FROM stock_lots sl
    LEFT JOIN products p ON sl.product_id = p.product_id
    WHERE p.product_id IS NULL

    UNION ALL

    SELECT COUNT(*)
    FROM stock_lots sl
    LEFT JOIN suppliers s ON sl.supplier_id = s.supplier_id
    WHERE sl.supplier_id IS NOT NULL
      AND s.supplier_id IS NULL

    UNION ALL

    SELECT COUNT(*)
    FROM sale_items si
    LEFT JOIN sales s ON si.sale_id = s.sale_id
    WHERE s.sale_id IS NULL

    UNION ALL

    SELECT COUNT(*)
    FROM sale_items si
    LEFT JOIN products p ON si.product_id = p.product_id
    WHERE p.product_id IS NULL

    UNION ALL

    SELECT COUNT(*)
    FROM sale_items si
    LEFT JOIN stock_lots sl ON si.lot_id = sl.lot_id
    WHERE si.lot_id IS NOT NULL
      AND sl.lot_id IS NULL

    UNION ALL

    SELECT COUNT(*)
    FROM inventory_movements im
    LEFT JOIN products p ON im.product_id = p.product_id
    WHERE p.product_id IS NULL

    UNION ALL

    SELECT COUNT(*)
    FROM inventory_movements im
    LEFT JOIN stock_lots sl ON im.lot_id = sl.lot_id
    WHERE im.lot_id IS NOT NULL
      AND sl.lot_id IS NULL

    UNION ALL

    SELECT COUNT(*)
    FROM inventory_movements im
    LEFT JOIN sales s ON im.sale_id = s.sale_id
    WHERE im.sale_id IS NOT NULL
      AND s.sale_id IS NULL
) AS orphan_summary;
