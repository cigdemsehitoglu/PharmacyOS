
-- ============================================================
-- DailyMed Label Analysis
-- Pharmaceutical Data Intelligence and Analytics Platform
-- ============================================================

-- 1. Total DailyMed labels
SELECT
    COUNT(*) AS total_labels
FROM dailymed_labels;


-- 2. Unique label identifiers
SELECT
    COUNT(DISTINCT set_id) AS unique_label_set_ids
FROM dailymed_labels
WHERE set_id IS NOT NULL;


-- 3. Total label-product relationships
SELECT
    COUNT(*) AS total_label_product_links
FROM dailymed_label_products;


-- 4. Labels linked to products
SELECT
    COUNT(DISTINCT set_id) AS linked_label_count
FROM dailymed_label_products;


-- 5. Products linked to multiple labels
SELECT
    product_id,
    COUNT(DISTINCT set_id) AS label_count
FROM dailymed_label_products
GROUP BY product_id
HAVING COUNT(DISTINCT set_id) > 1
ORDER BY label_count DESC
LIMIT 20;


-- 6. Labels without product relationships
SELECT
    COUNT(*) AS labels_without_product_links
FROM dailymed_labels dl
WHERE NOT EXISTS (
    SELECT 1
    FROM dailymed_label_products dlp
    WHERE dlp.set_id = dl.set_id
);


-- 7. Label-product relationship coverage
SELECT
    COUNT(DISTINCT dlp.product_id) AS linked_product_count,
    COUNT(DISTINCT dlp.set_id) AS linked_label_count
FROM dailymed_label_products dlp
JOIN dailymed_labels dl
    ON dl.set_id = dlp.set_id
JOIN products p
    ON p.product_id = dlp.product_id;
