
-- ============================================================
-- Route Analysis
-- Pharmaceutical Data Intelligence and Analytics Platform
-- ============================================================

-- 1. Total route records
SELECT
    COUNT(*) AS total_route_records
FROM products
WHERE route IS NOT NULL;


-- 2. Unique administration routes
SELECT
    COUNT(DISTINCT route) AS unique_routes
FROM products
WHERE route IS NOT NULL;


-- 3. Route distribution
SELECT
    route,
    COUNT(*) AS product_count
FROM products
WHERE route IS NOT NULL
GROUP BY route
ORDER BY product_count DESC;


-- 4. Products without route information
SELECT
    COUNT(*) AS missing_route_count
FROM products
WHERE route IS NULL;


-- 5. Route percentage distribution
SELECT
    route,
    COUNT(*) AS product_count,
    ROUND(
        COUNT(*) * 100.0 /
        NULLIF(
            (SELECT COUNT(*) FROM products WHERE route IS NOT NULL),
            0
        ),
        2
    ) AS percentage
FROM products
WHERE route IS NOT NULL
GROUP BY route
ORDER BY product_count DESC;
