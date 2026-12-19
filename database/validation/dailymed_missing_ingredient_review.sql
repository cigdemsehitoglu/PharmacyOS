
-- PharmacyOS
-- Phase 2: DailyMed Missing Ingredient Review
-- Read-only investigation.

-- CHECK 1: Products without ingredients but linked to DailyMed

SELECT
    p.product_id,
    p.ndc,
    p.product_name,
    p.product_type,
    p.dosage_form,
    COUNT(dlp.product_id) AS dailymed_link_count
FROM products p
JOIN dailymed_label_products dlp
    ON dlp.product_id = p.product_id
WHERE NOT EXISTS (
    SELECT 1
    FROM drug_ingredients di
    WHERE di.product_id = p.product_id
)
GROUP BY
    p.product_id,
    p.ndc,
    p.product_name,
    p.product_type,
    p.dosage_form
ORDER BY p.product_id;


-- CHECK 2: DailyMed label metadata for these products

SELECT
    p.product_id,
    p.ndc,
    p.product_name,
    dlp.set_id,
    dl.document_id,
    dl.title,
    dl.published_date,
    dl.manufacturer,
    dl.category,
    dl.source_filename
FROM products p
JOIN dailymed_label_products dlp
    ON dlp.product_id = p.product_id
JOIN dailymed_labels dl
    ON dl.set_id = dlp.set_id
WHERE NOT EXISTS (
    SELECT 1
    FROM drug_ingredients di
    WHERE di.product_id = p.product_id
)
ORDER BY p.product_id;
