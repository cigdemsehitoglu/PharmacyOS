
-- PharmacyOS
-- Phase 2: Foreign Key Validation
-- File: database/validation/foreign_key_checks.sql
-- Read-only validation. No data is modified.

-- =====================================================
-- CHECK 1: LIST ALL FOREIGN KEY CONSTRAINTS
-- =====================================================

SELECT
    tc.table_name AS source_table,
    kcu.column_name AS source_column,
    ccu.table_name AS referenced_table,
    ccu.column_name AS referenced_column,
    tc.constraint_name
FROM information_schema.table_constraints tc
JOIN information_schema.key_column_usage kcu
    ON tc.constraint_name = kcu.constraint_name
    AND tc.constraint_schema = kcu.constraint_schema
JOIN information_schema.constraint_column_usage ccu
    ON tc.constraint_name = ccu.constraint_name
    AND tc.constraint_schema = ccu.constraint_schema
WHERE tc.constraint_type = 'FOREIGN KEY'
  AND tc.table_schema = 'public'
ORDER BY tc.table_name, kcu.column_name;


-- =====================================================
-- CHECK 2: DRUG INGREDIENTS -> PRODUCTS
-- =====================================================

SELECT
    'drug_ingredients -> products' AS relationship,
    COUNT(*) AS orphan_count
FROM drug_ingredients di
LEFT JOIN products p
    ON di.product_id = p.product_id
WHERE p.product_id IS NULL;


-- =====================================================
-- CHECK 3: PRODUCT PACKAGES -> PRODUCTS
-- =====================================================

SELECT
    'product_packages -> products' AS relationship,
    COUNT(*) AS orphan_count
FROM product_packages pp
LEFT JOIN products p
    ON pp.product_id = p.product_id
WHERE p.product_id IS NULL;


-- =====================================================
-- CHECK 4: STOCK LOTS -> PRODUCTS
-- =====================================================

SELECT
    'stock_lots -> products' AS relationship,
    COUNT(*) AS orphan_count
FROM stock_lots sl
LEFT JOIN products p
    ON sl.product_id = p.product_id
WHERE p.product_id IS NULL;


-- =====================================================
-- CHECK 5: STOCK LOTS -> SUPPLIERS
-- =====================================================

SELECT
    'stock_lots -> suppliers' AS relationship,
    COUNT(*) AS orphan_count
FROM stock_lots sl
LEFT JOIN suppliers s
    ON sl.supplier_id = s.supplier_id
WHERE sl.supplier_id IS NOT NULL
  AND s.supplier_id IS NULL;


-- =====================================================
-- CHECK 6: SALE ITEMS -> SALES
-- =====================================================

SELECT
    'sale_items -> sales' AS relationship,
    COUNT(*) AS orphan_count
FROM sale_items si
LEFT JOIN sales s
    ON si.sale_id = s.sale_id
WHERE s.sale_id IS NULL;


-- =====================================================
-- CHECK 7: SALE ITEMS -> PRODUCTS
-- =====================================================

SELECT
    'sale_items -> products' AS relationship,
    COUNT(*) AS orphan_count
FROM sale_items si
LEFT JOIN products p
    ON si.product_id = p.product_id
WHERE p.product_id IS NULL;


-- =====================================================
-- CHECK 8: SALE ITEMS -> STOCK LOTS
-- =====================================================

SELECT
    'sale_items -> stock_lots' AS relationship,
    COUNT(*) AS orphan_count
FROM sale_items si
LEFT JOIN stock_lots sl
    ON si.lot_id = sl.lot_id
WHERE si.lot_id IS NOT NULL
  AND sl.lot_id IS NULL;


-- =====================================================
-- CHECK 9: INVENTORY MOVEMENTS -> PRODUCTS
-- =====================================================

SELECT
    'inventory_movements -> products' AS relationship,
    COUNT(*) AS orphan_count
FROM inventory_movements im
LEFT JOIN products p
    ON im.product_id = p.product_id
WHERE p.product_id IS NULL;


-- =====================================================
-- CHECK 10: INVENTORY MOVEMENTS -> STOCK LOTS
-- =====================================================

SELECT
    'inventory_movements -> stock_lots' AS relationship,
    COUNT(*) AS orphan_count
FROM inventory_movements im
LEFT JOIN stock_lots sl
    ON im.lot_id = sl.lot_id
WHERE im.lot_id IS NOT NULL
  AND sl.lot_id IS NULL;


-- =====================================================
-- CHECK 11: INVENTORY MOVEMENTS -> SALES
-- =====================================================

SELECT
    'inventory_movements -> sales' AS relationship,
    COUNT(*) AS orphan_count
FROM inventory_movements im
LEFT JOIN sales s
    ON im.sale_id = s.sale_id
WHERE im.sale_id IS NOT NULL
  AND s.sale_id IS NULL;
