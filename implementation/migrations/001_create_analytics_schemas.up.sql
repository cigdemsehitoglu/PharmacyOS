-- PharmacyOS migration 001: create isolated analytical schemas.
-- Execute only after reviewing the read-only preflight and approving this DDL.
-- This migration does not modify the public schema or its source relations.

BEGIN;

DO $migration$
DECLARE
    v_existing_schemas text[];
    v_created_schemas text[] := ARRAY[]::text[];
    v_schema text;
BEGIN
    IF current_database() <> 'pharmacyos' THEN
        RAISE EXCEPTION
            'Migration 001 may run only in database pharmacyos; current database is %.',
            current_database();
    END IF;

    IF current_setting('transaction_read_only') <> 'off' THEN
        RAISE EXCEPTION 'Migration 001 requires a read-write transaction.';
    END IF;

    SELECT array_agg(nspname ORDER BY nspname)
    INTO v_existing_schemas
    FROM pg_namespace
    WHERE nspname IN (
        'pharmacyos_admin',
        'staging',
        'intermediate',
        'core',
        'marts'
    );

    IF v_existing_schemas IS NOT NULL THEN
        RAISE EXCEPTION
            'Migration 001 requires unused target schema names. Existing schemas: %. Inspect and reconcile them manually; migration stopped.',
            array_to_string(v_existing_schemas, ', ');
    END IF;

    CREATE SCHEMA pharmacyos_admin;

    CREATE TABLE pharmacyos_admin.schema_migrations (
        migration_id text PRIMARY KEY,
        migration_name text NOT NULL,
        applied_at timestamptz NOT NULL DEFAULT clock_timestamp(),
        applied_by name NOT NULL DEFAULT current_user,
        created_schemas text[] NOT NULL DEFAULT ARRAY[]::text[]
    );

    FOREACH v_schema IN ARRAY ARRAY['staging', 'intermediate', 'core', 'marts'] LOOP
        EXECUTE format('CREATE SCHEMA %I', v_schema);
        v_created_schemas := array_append(v_created_schemas, v_schema);
    END LOOP;

    INSERT INTO pharmacyos_admin.schema_migrations (
        migration_id,
        migration_name,
        created_schemas
    )
    VALUES (
        '001_create_analytics_schemas',
        'Create isolated analytical schemas',
        v_created_schemas
    );
END;
$migration$;

COMMIT;
