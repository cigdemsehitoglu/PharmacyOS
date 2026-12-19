-- DESIGN DRAFT ONLY.
-- DO NOT EXECUTE AGAINST THE PHARMACYOS DATABASE.
-- This file is a migration design artifact, not an approved migration.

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
        CHECK (source_checksum IS NULL OR source_checksum ~ '^[0-9a-fA-F]{64}$'),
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
    watermark_value TEXT NOT NULL,
    source_version TEXT,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_successful_batch_id UUID
        REFERENCES etl_control.etl_batches(batch_id),
    PRIMARY KEY (source_name, watermark_type)
);

CREATE TABLE etl_control.etl_checkpoints (
    batch_id UUID NOT NULL
        REFERENCES etl_control.etl_batches(batch_id),
    source_name TEXT NOT NULL
        CHECK (source_name IN ('fda', 'dailymed', 'nppes', 'rxnorm', 'rxclass')),
    checkpoint_key TEXT NOT NULL,
    checkpoint_value JSONB NOT NULL,
    status TEXT NOT NULL DEFAULT 'completed'
        CHECK (status IN ('running', 'completed', 'failed')),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (batch_id, checkpoint_key)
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
    hash_algorithm TEXT NOT NULL DEFAULT 'sha256',
    canonicalization_version INTEGER NOT NULL DEFAULT 1
        CHECK (canonicalization_version > 0),
    source_version TEXT,
    last_seen_batch_id UUID NOT NULL
        REFERENCES etl_control.etl_batches(batch_id),
    last_changed_batch_id UUID NOT NULL
        REFERENCES etl_control.etl_batches(batch_id),
    last_seen_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (source_name, entity_type, source_record_key)
);

CREATE INDEX ix_etl_record_state_last_seen_batch
    ON etl_control.etl_record_state (last_seen_batch_id);

CREATE TABLE etl_control.etl_change_log (
    change_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    batch_id UUID NOT NULL
        REFERENCES etl_control.etl_batches(batch_id),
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
    )
);

CREATE INDEX ix_etl_change_log_batch
    ON etl_control.etl_change_log (batch_id);

CREATE INDEX ix_etl_change_log_source_record
    ON etl_control.etl_change_log (
        source_name,
        entity_type,
        source_record_key
    );
