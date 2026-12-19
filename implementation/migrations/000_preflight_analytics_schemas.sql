-- Read-only migration preflight. Save and review every result before DDL.
BEGIN;
SET TRANSACTION READ ONLY;

SELECT
    current_database() AS database_name,
    CASE
        WHEN current_database() = 'pharmacyos' THEN 'PASS'
        ELSE 'STOP_WRONG_DATABASE'
    END AS database_guard,
    current_user AS execution_role,
    current_setting('server_version') AS postgresql_version,
    current_setting('transaction_read_only') AS transaction_read_only,
    has_database_privilege(current_user, current_database(), 'CREATE') AS can_create_schema;

SELECT
    expected.schema_name,
    (n.oid IS NOT NULL) AS schema_exists,
    COUNT(c.oid) FILTER (WHERE c.relkind IN ('r', 'p', 'v', 'm', 'f')) AS relation_count
FROM (VALUES
    ('public'),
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

COMMIT;
