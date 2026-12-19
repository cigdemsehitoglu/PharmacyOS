
-- PharmacyOS
-- Phase 2: Primary Key Validation
-- File: database/validation/primary_key_checks.sql
-- Read-only validation.

-- CHECK 1: List all primary key constraints.

SELECT
    tc.table_name,
    kcu.column_name,
    tc.constraint_name,
    'PRIMARY KEY FOUND' AS validation_status
FROM information_schema.table_constraints tc
JOIN information_schema.key_column_usage kcu
    ON tc.constraint_name = kcu.constraint_name
    AND tc.constraint_schema = kcu.constraint_schema
WHERE tc.table_schema = 'public'
  AND tc.constraint_type = 'PRIMARY KEY'
ORDER BY tc.table_name, kcu.ordinal_position;


-- CHECK 2: Find public tables without a primary key.

SELECT
    t.table_name,
    'MISSING PRIMARY KEY' AS validation_status
FROM information_schema.tables t
WHERE t.table_schema = 'public'
  AND t.table_type = 'BASE TABLE'
  AND NOT EXISTS (
      SELECT 1
      FROM information_schema.table_constraints tc
      WHERE tc.table_schema = t.table_schema
        AND tc.table_name = t.table_name
        AND tc.constraint_type = 'PRIMARY KEY'
  )
ORDER BY t.table_name;
