-- PHARMACYOS ETL CONTROL MIGRATION
-- DESIGN DRAFT ONLY - NOT APPROVED FOR EXECUTION.
-- Requires disposable PostgreSQL validation and explicit authorization.
-- Do not execute against the PharmacyOS production database.

CREATE SCHEMA etl_control;

CREATE TABLE etl_control.etl_batches (
    batch_id UUID PRIMARY KEY,
    source_name TEXT NOT NULL
        CHECK (source_name IN ('fda', 'dailymed', 'nppes', 'rxnorm', 'rxclass')),
    source_version TEXT,
    run_mode TEXT NOT NULL
        CHECK (run_mode IN ('full_snapshot', 'snapshot_compare', 'file_delta', 'retry')),
    status TEXT NOT NULL DEFAULT 'running'
        CHECK (status IN ('running', 'success', 'failed', 'partial')),
    source_uri TEXT,
    source_checksum VARCHAR(64)
        CHECK (
            source_checksum IS NULL
            OR source_checksum ~ '^[0-9a-fA-F]{64}$'
        ),
    records_read BIGINT NOT NULL DEFAULT 0 CHECK (records_read >= 0),
    records_new BIGINT NOT NULL DEFAULT 0 CHECK (records_new >= 0),
    records_changed BIGINT NOT NULL DEFAULT 0 CHECK (records_changed >= 0),
    records_unchanged BIGINT NOT NULL DEFAULT 0 CHECK (records_unchanged >= 0),
    records_loaded BIGINT NOT NULL DEFAULT 0 CHECK (records_loaded >= 0),
    records_rejected BIGINT NOT NULL DEFAULT 0 CHECK (records_rejected >= 0),
    started_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    finished_at TIMESTAMPTZ,
    error_message TEXT,
    code_version TEXT,
    configuration_hash VARCHAR(64),
    CONSTRAINT uq_etl_batches_batch_source
        UNIQUE (batch_id, source_name),
    CONSTRAINT ck_etl_batches_finished_state CHECK (
        (status = 'running' AND finished_at IS NULL)
        OR
        (status <> 'running' AND finished_at IS NOT NULL)
    ),
    CONSTRAINT ck_etl_batches_finished_after_started CHECK (
        finished_at IS NULL OR finished_at >= started_at
    )
);

CREATE UNIQUE INDEX uq_etl_batches_one_running_per_source
    ON etl_control.etl_batches (source_name)
    WHERE status = 'running';

CREATE INDEX ix_etl_batches_source_started
    ON etl_control.etl_batches (source_name, started_at DESC);

CREATE INDEX ix_etl_batches_status_started
    ON etl_control.etl_batches (status, started_at DESC);


CREATE TABLE etl_control.etl_watermarks (
    source_name TEXT NOT NULL
        CHECK (source_name IN ('fda', 'dailymed', 'nppes', 'rxnorm', 'rxclass')),
    watermark_type TEXT NOT NULL,
    watermark_value TEXT NOT NULL
        CHECK (length(btrim(watermark_value)) > 0),
    source_version TEXT,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_successful_batch_id UUID NOT NULL,
    CONSTRAINT pk_etl_watermarks
        PRIMARY KEY (source_name, watermark_type),
    CONSTRAINT fk_etl_watermarks_batch_source
        FOREIGN KEY (last_successful_batch_id, source_name)
        REFERENCES etl_control.etl_batches (batch_id, source_name)
);


CREATE TABLE etl_control.etl_checkpoints (
    batch_id UUID NOT NULL,
    source_name TEXT NOT NULL
        CHECK (source_name IN ('fda', 'dailymed', 'nppes', 'rxnorm', 'rxclass')),
    checkpoint_key TEXT NOT NULL,
    checkpoint_value JSONB NOT NULL,
    status TEXT NOT NULL DEFAULT 'completed'
        CHECK (status IN ('running', 'completed', 'failed')),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_etl_checkpoints
        PRIMARY KEY (batch_id, checkpoint_key),
    CONSTRAINT ck_etl_checkpoints_key
        CHECK (length(btrim(checkpoint_key)) > 0),
    CONSTRAINT fk_etl_checkpoints_batch_source
        FOREIGN KEY (batch_id, source_name)
        REFERENCES etl_control.etl_batches (batch_id, source_name)
);

CREATE INDEX ix_etl_checkpoints_source_updated
    ON etl_control.etl_checkpoints (source_name, updated_at DESC);


CREATE TABLE etl_control.etl_record_state (
    source_name TEXT NOT NULL
        CHECK (source_name IN ('fda', 'dailymed', 'nppes', 'rxnorm', 'rxclass')),
    entity_type TEXT NOT NULL,
    source_record_key TEXT NOT NULL,
    record_hash VARCHAR(64) NOT NULL
        CHECK (record_hash ~ '^[0-9a-fA-F]{64}$'),
    hash_algorithm TEXT NOT NULL DEFAULT 'sha256'
        CHECK (hash_algorithm = 'sha256'),
    canonicalization_version INTEGER NOT NULL DEFAULT 1
        CHECK (canonicalization_version > 0),
    source_version TEXT,
    last_seen_batch_id UUID NOT NULL,
    last_changed_batch_id UUID NOT NULL,
    last_seen_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_etl_record_state
        PRIMARY KEY (source_name, entity_type, source_record_key),
    CONSTRAINT ck_etl_record_state_keys CHECK (
        length(btrim(entity_type)) > 0
        AND length(btrim(source_record_key)) > 0
    ),
    CONSTRAINT fk_etl_record_state_last_seen
        FOREIGN KEY (last_seen_batch_id, source_name)
        REFERENCES etl_control.etl_batches (batch_id, source_name),
    CONSTRAINT fk_etl_record_state_last_changed
        FOREIGN KEY (last_changed_batch_id, source_name)
        REFERENCES etl_control.etl_batches (batch_id, source_name)
);

CREATE INDEX ix_etl_record_state_last_seen_batch
    ON etl_control.etl_record_state (last_seen_batch_id);


CREATE TABLE etl_control.etl_change_log (
    change_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    batch_id UUID NOT NULL,
    source_name TEXT NOT NULL
        CHECK (source_name IN ('fda', 'dailymed', 'nppes', 'rxnorm', 'rxclass')),
    entity_type TEXT NOT NULL,
    source_record_key TEXT NOT NULL,
    change_type TEXT NOT NULL
        CHECK (change_type IN (
            'new',
            'changed',
            'file_added',
            'file_changed',
            'file_removed',
            'removed_from_snapshot'
        )),
    old_hash VARCHAR(64),
    new_hash VARCHAR(64),
    detected_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_etl_change_log_batch_record
        UNIQUE (batch_id, source_name, entity_type, source_record_key),
    CONSTRAINT ck_etl_change_log_old_hash CHECK (
        old_hash IS NULL OR old_hash ~ '^[0-9a-fA-F]{64}$'
    ),
    CONSTRAINT ck_etl_change_log_new_hash CHECK (
        new_hash IS NULL OR new_hash ~ '^[0-9a-fA-F]{64}$'
    ),
    CONSTRAINT fk_etl_change_log_batch_source
        FOREIGN KEY (batch_id, source_name)
        REFERENCES etl_control.etl_batches (batch_id, source_name)
);

CREATE INDEX ix_etl_change_log_batch
    ON etl_control.etl_change_log (batch_id);

CREATE INDEX ix_etl_change_log_source_record
    ON etl_control.etl_change_log (
        source_name,
        entity_type,
        source_record_key
    );


-- Prevent changes to a terminal batch and preserve batch identity.
CREATE FUNCTION etl_control.guard_etl_batch_update()
RETURNS TRIGGER
LANGUAGE plpgsql
SET search_path = pg_catalog, etl_control
AS $$
BEGIN
    IF NEW.batch_id IS DISTINCT FROM OLD.batch_id
       OR NEW.source_name IS DISTINCT FROM OLD.source_name THEN
        RAISE EXCEPTION 'ETL batch identity is immutable';
    END IF;

    IF OLD.status <> 'running' THEN
        RAISE EXCEPTION 'Terminal ETL batches are immutable';
    END IF;

    RETURN NEW;
END;
$$;

CREATE TRIGGER trg_etl_batches_guard_update
BEFORE UPDATE ON etl_control.etl_batches
FOR EACH ROW
EXECUTE FUNCTION etl_control.guard_etl_batch_update();


-- Advance a watermark only for a real, successful batch of the same source.
-- The caller must validate source-specific progression before calling.
-- The expected previous value prevents lost updates under concurrency.
CREATE FUNCTION etl_control.advance_watermark(
    p_source_name TEXT,
    p_watermark_type TEXT,
    p_watermark_value TEXT,
    p_batch_id UUID,
    p_source_version TEXT DEFAULT NULL,
    p_expected_watermark_value TEXT DEFAULT NULL
)
RETURNS etl_control.etl_watermarks
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = pg_catalog, etl_control
AS $$
DECLARE
    v_batch_status TEXT;
    v_current_value TEXT;
    v_has_current BOOLEAN;
    v_result etl_control.etl_watermarks%ROWTYPE;
BEGIN
    IF p_source_name IS NULL OR length(btrim(p_source_name)) = 0 THEN
        RAISE EXCEPTION 'Source name cannot be empty';
    END IF;

    IF p_watermark_type IS NULL OR length(btrim(p_watermark_type)) = 0 THEN
        RAISE EXCEPTION 'Watermark type cannot be empty';
    END IF;

    IF p_watermark_value IS NULL OR length(btrim(p_watermark_value)) = 0 THEN
        RAISE EXCEPTION 'Watermark value cannot be empty';
    END IF;

    IF p_batch_id IS NULL THEN
        RAISE EXCEPTION 'Batch ID is required';
    END IF;

    -- Serialize changes to this source/watermark key.
    PERFORM pg_catalog.pg_advisory_xact_lock(
        pg_catalog.hashtextextended(
            p_source_name || ':' || p_watermark_type,
            0
        )
    );

    -- Lock and validate the actual parent batch.
    SELECT b.status
    INTO v_batch_status
    FROM etl_control.etl_batches AS b
    WHERE b.batch_id = p_batch_id
      AND b.source_name = p_source_name
    FOR UPDATE;

    IF NOT FOUND THEN
        RAISE EXCEPTION
            'Batch does not exist for the specified source';
    END IF;

    IF v_batch_status <> 'success' THEN
        RAISE EXCEPTION
            'Watermark advancement requires a successful batch';
    END IF;

    -- Read the current watermark under a row lock.
    SELECT w.watermark_value
    INTO v_current_value
    FROM etl_control.etl_watermarks AS w
    WHERE w.source_name = p_source_name
      AND w.watermark_type = p_watermark_type
    FOR UPDATE;

    v_has_current := FOUND;

    IF v_has_current THEN
        IF p_expected_watermark_value IS DISTINCT FROM v_current_value THEN
            RAISE EXCEPTION
                'Watermark changed concurrently; reload and retry';
        END IF;
    ELSE
        IF p_expected_watermark_value IS NOT NULL THEN
            RAISE EXCEPTION
                'Expected previous watermark does not exist';
        END IF;
    END IF;

    INSERT INTO etl_control.etl_watermarks (
        source_name,
        watermark_type,
        watermark_value,
        source_version,
        updated_at,
        last_successful_batch_id
    )
    VALUES (
        p_source_name,
        p_watermark_type,
        p_watermark_value,
        p_source_version,
        CURRENT_TIMESTAMP,
        p_batch_id
    )
    ON CONFLICT (source_name, watermark_type)
    DO UPDATE SET
        watermark_value = EXCLUDED.watermark_value,
        source_version = EXCLUDED.source_version,
        updated_at = EXCLUDED.updated_at,
        last_successful_batch_id = EXCLUDED.last_successful_batch_id
    RETURNING * INTO v_result;

    RETURN v_result;
END;
$$;


-- Do not expose the SECURITY DEFINER function to PUBLIC by default.
-- Grant EXECUTE later to the verified ETL database role.
REVOKE ALL ON FUNCTION etl_control.advance_watermark(
    TEXT, TEXT, TEXT, UUID, TEXT, TEXT
) FROM PUBLIC;

-- Public receives no direct control-table DML privileges.
REVOKE ALL ON ALL TABLES IN SCHEMA etl_control FROM PUBLIC;
