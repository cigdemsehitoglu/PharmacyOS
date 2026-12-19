-- PharmacyOS migration 001 rollback.
-- Drops only schemas recorded as created by migration 001.
-- DROP SCHEMA intentionally has no CASCADE; non-empty schemas stop rollback.
-- The pharmacyos_admin schema and migration ledger remain for auditability.

BEGIN;

DO $rollback$
DECLARE
    v_created_schemas text[];
    v_schema text;
BEGIN
    IF current_database() <> 'pharmacyos' THEN
        RAISE EXCEPTION
            'Migration 001 rollback may run only in database pharmacyos; current database is %.',
            current_database();
    END IF;

    IF current_setting('transaction_read_only') <> 'off' THEN
        RAISE EXCEPTION 'Migration 001 rollback requires a read-write transaction.';
    END IF;

    IF to_regclass('pharmacyos_admin.schema_migrations') IS NULL THEN
        RAISE EXCEPTION 'Migration ledger is missing; rollback refused.';
    END IF;

    SELECT created_schemas
    INTO v_created_schemas
    FROM pharmacyos_admin.schema_migrations
    WHERE migration_id = '001_create_analytics_schemas';

    IF NOT FOUND THEN
        RAISE EXCEPTION 'Migration 001 is not present in the migration ledger; rollback refused.';
    END IF;

    IF v_created_schemas IS NULL OR EXISTS (
        SELECT 1
        FROM unnest(v_created_schemas) AS item(schema_name)
        WHERE schema_name NOT IN ('staging', 'intermediate', 'core', 'marts')
    ) THEN
        RAISE EXCEPTION 'Migration ledger contains an unexpected schema list; rollback refused.';
    END IF;

    FOR v_schema IN
        SELECT item.schema_name
        FROM unnest(v_created_schemas) AS item(schema_name)
        ORDER BY array_position(v_created_schemas, item.schema_name) DESC
    LOOP
        IF EXISTS (SELECT 1 FROM pg_namespace WHERE nspname = v_schema) THEN
            EXECUTE format('DROP SCHEMA %I', v_schema);
        END IF;
    END LOOP;

    DELETE FROM pharmacyos_admin.schema_migrations
    WHERE migration_id = '001_create_analytics_schemas';
END;
$rollback$;

COMMIT;
