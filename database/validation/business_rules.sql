
-- ============================================================
-- PharmacyOS
-- Phase 2: Data Validation & Quality
-- File: business_rules.sql
-- Purpose: Validate pharmaceutical and operational business rules.
-- Read-only: No database records are modified.
-- ============================================================


-- ============================================================
-- CHECK 1: STOCK QUANTITY CONSISTENCY
-- On-hand quantity must not exceed received quantity.
-- ============================================================

SELECT
    'STOCK_QUANTITY_INVALID' AS issue_type,
    lot_id::TEXT AS record_id,
    product_id::TEXT AS related_id,
    quantity_received::TEXT AS expected_value,
    quantity_on_hand::TEXT AS actual_value
FROM stock_lots
WHERE quantity_on_hand > quantity_received
   OR quantity_on_hand < 0
   OR quantity_received <= 0;


-- ============================================================
-- CHECK 2: STOCK LOT DATE CONSISTENCY
-- Expiration date must not precede received date.
-- ============================================================

SELECT
    'STOCK_DATE_INVALID' AS issue_type,
    lot_id::TEXT AS record_id,
    product_id::TEXT AS related_id,
    received_date::TEXT AS expected_value,
    expiration_date::TEXT AS actual_value
FROM stock_lots
WHERE expiration_date IS NOT NULL
  AND expiration_date < received_date;


-- ============================================================
-- CHECK 3: SALE ITEM PRODUCT-LOT CONSISTENCY
-- Sale item product must match the linked stock lot product.
-- ============================================================

SELECT
    'SALE_ITEM_PRODUCT_LOT_MISMATCH' AS issue_type,
    si.sale_item_id::TEXT AS record_id,
    si.lot_id::TEXT AS related_id,
    si.product_id::TEXT AS expected_value,
    sl.product_id::TEXT AS actual_value
FROM sale_items si
JOIN stock_lots sl ON si.lot_id = sl.lot_id
WHERE si.product_id <> sl.product_id;


-- ============================================================
-- CHECK 4: INVENTORY MOVEMENT PRODUCT-LOT CONSISTENCY
-- Movement product must match the linked stock lot product.
-- ============================================================

SELECT
    'MOVEMENT_PRODUCT_LOT_MISMATCH' AS issue_type,
    im.movement_id::TEXT AS record_id,
    im.lot_id::TEXT AS related_id,
    im.product_id::TEXT AS expected_value,
    sl.product_id::TEXT AS actual_value
FROM inventory_movements im
JOIN stock_lots sl ON im.lot_id = sl.lot_id
WHERE im.product_id <> sl.product_id;


-- ============================================================
-- CHECK 5: SALE TOTAL CONSISTENCY
-- Sale total must equal the sum of its sale item line totals.
-- ============================================================

SELECT
    'SALE_TOTAL_MISMATCH' AS issue_type,
    s.sale_id::TEXT AS record_id,
    s.sale_number AS related_id,
    s.total_amount::TEXT AS expected_value,
    COALESCE(SUM(si.line_total), 0)::TEXT AS actual_value
FROM sales s
LEFT JOIN sale_items si ON si.sale_id = s.sale_id
GROUP BY s.sale_id, s.sale_number, s.total_amount
HAVING s.total_amount <> COALESCE(SUM(si.line_total), 0);


-- ============================================================
-- CHECK 6: DUPLICATE PRODUCT-LOT COMBINATIONS
-- Each product should have a unique lot number.
-- ============================================================

SELECT
    'DUPLICATE_PRODUCT_LOT' AS issue_type,
    MIN(lot_id)::TEXT AS record_id,
    product_id::TEXT AS related_id,
    '1 record per product and lot number' AS expected_value,
    COUNT(*)::TEXT AS actual_value
FROM stock_lots
GROUP BY product_id, lot_number
HAVING COUNT(*) > 1;


-- ============================================================
-- CHECK 7: COMPLETED SALES WITHOUT SALE ITEMS
-- These records should be reviewed.
-- ============================================================

SELECT
    'COMPLETED_SALE_WITHOUT_ITEMS' AS issue_type,
    s.sale_id::TEXT AS record_id,
    s.sale_number AS related_id,
    'At least 1 sale item' AS expected_value,
    '0 sale items' AS actual_value
FROM sales s
LEFT JOIN sale_items si ON si.sale_id = s.sale_id
WHERE s.sale_status = 'COMPLETED'
GROUP BY s.sale_id, s.sale_number
HAVING COUNT(si.sale_item_id) = 0;


-- ============================================================
-- CHECK 8: EXPIRED STOCK WITH REMAINING QUANTITY
-- Review expired stock that still has available quantity.
-- This is a review warning, not automatically a data error.
-- ============================================================

SELECT
    'EXPIRED_STOCK_REVIEW' AS issue_type,
    lot_id::TEXT AS record_id,
    product_id::TEXT AS related_id,
    'Expired stock should be reviewed' AS expected_value,
    quantity_on_hand::TEXT AS actual_value
FROM stock_lots
WHERE expiration_date < CURRENT_DATE
  AND quantity_on_hand > 0;


-- ============================================================
-- CHECK 9: NEGATIVE OR ZERO SALE ITEM VALUES
-- Database constraints should prevent these values.
-- ============================================================

SELECT
    'INVALID_SALE_ITEM_VALUE' AS issue_type,
    sale_item_id::TEXT AS record_id,
    sale_id::TEXT AS related_id,
    'quantity > 0 and unit_price >= 0' AS expected_value,
    CONCAT(
        'quantity=', quantity,
        ', unit_price=', unit_price
    ) AS actual_value
FROM sale_items
WHERE quantity <= 0
   OR unit_price < 0;


-- ============================================================
-- CHECK 10: INVENTORY MOVEMENT TYPE REVIEW
-- A SALE movement should reference a sale.
-- ============================================================

SELECT
    'SALE_MOVEMENT_WITHOUT_SALE_REFERENCE' AS issue_type,
    movement_id::TEXT AS record_id,
    product_id::TEXT AS related_id,
    'sale_id must not be NULL for SALE movement' AS expected_value,
    'sale_id is NULL' AS actual_value
FROM inventory_movements
WHERE movement_type = 'SALE'
  AND sale_id IS NULL;


-- ============================================================
-- END OF BUSINESS RULE VALIDATION
-- ============================================================
