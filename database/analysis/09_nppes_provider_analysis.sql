
-- ============================================================
-- NPPES Provider Analysis
-- Pharmaceutical Data Intelligence and Analytics Platform
-- ============================================================

-- 1. Total provider records
SELECT
    COUNT(*) AS total_providers
FROM nppes_providers;


-- 2. Unique NPI count
SELECT
    COUNT(DISTINCT npi) AS unique_npi_count
FROM nppes_providers
WHERE npi IS NOT NULL;


-- 3. Provider records with organization information
SELECT
    COUNT(*) AS total_providers,
    COUNT(organization_name) AS providers_with_organization_name,
    COUNT(*) - COUNT(organization_name) AS providers_without_organization_name
FROM nppes_providers;


-- 4. Provider taxonomy distribution
SELECT
    taxonomy_code,
    COUNT(*) AS provider_count
FROM nppes_provider_taxonomies
WHERE taxonomy_code IS NOT NULL
GROUP BY taxonomy_code
ORDER BY provider_count DESC
LIMIT 20;


-- 5. Providers with multiple taxonomy records
SELECT
    npi,
    COUNT(*) AS taxonomy_record_count
FROM nppes_provider_taxonomies
GROUP BY npi
HAVING COUNT(*) > 1
ORDER BY taxonomy_record_count DESC
LIMIT 20;


-- 6. Providers without taxonomy records
SELECT
    COUNT(*) AS providers_without_taxonomy
FROM nppes_providers np
WHERE NOT EXISTS (
    SELECT 1
    FROM nppes_provider_taxonomies npt
    WHERE npt.npi = np.npi
);


-- 7. Taxonomy record summary
SELECT
    COUNT(*) AS total_taxonomy_records,
    COUNT(DISTINCT npi) AS providers_with_taxonomy,
    COUNT(DISTINCT taxonomy_code) AS unique_taxonomy_codes
FROM nppes_provider_taxonomies;
