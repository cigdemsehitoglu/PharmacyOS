-- Read-only migration postflight. Run immediately after the approved UP migration.
BEGIN;
SET TRANSACTION READ ONLY;

SELECT
    expected.schema_name,
    CASE WHEN n.oid IS NULL THEN 'MISSING' ELSE 'PRESENT' END AS schema_status,
    COUNT(c.oid) FILTER (WHERE c.relkind IN ('r', 'p', 'v', 'm', 'f')) AS relation_count
FROM (VALUES
    ('pharmacyos_admin'),
    ('staging'),
    ('intermediate'),
    ('core'),
    ('marts')
) AS expected(schema_name)
LEFT JOIN pg_namespace n
    ON n.nspname = expected.schema_name
LEFT JOIN pg_class c
    ON c.relnamespace = n.oid
GROUP BY expected.schema_name, n.oid
ORDER BY expected.schema_name;

SELECT
    COUNT(*) AS public_table_count,
    CASE WHEN COUNT(*) = 21 THEN 'BASELINE_MATCH' ELSE 'BASELINE_REVIEW_REQUIRED' END AS baseline_status
FROM pg_tables
WHERE schemaname = 'public';

SELECT
    COUNT(*) AS public_view_count,
    CASE WHEN COUNT(*) = 0 THEN 'BASELINE_MATCH' ELSE 'BASELINE_REVIEW_REQUIRED' END AS baseline_status
FROM pg_views
WHERE schemaname = 'public';

SELECT
    migration_id,
    migration_name,
    applied_at,
    applied_by,
    created_schemas
FROM pharmacyos_admin.schema_migrations
WHERE migration_id = '001_create_analytics_schemas';

COMMIT;
