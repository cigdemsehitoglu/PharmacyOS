-- PHARMACYOS ETL CONTROL ROLLBACK
-- DESIGN DRAFT ONLY - NOT APPROVED FOR EXECUTION.
-- Export required control history before rollback.
-- Confirm no batch or recovery operation is active.
-- This rollback must never affect the public schema.

DROP FUNCTION etl_control.advance_watermark(
    TEXT, TEXT, TEXT, UUID, TEXT, TEXT
);

DROP TRIGGER trg_etl_batches_guard_update
ON etl_control.etl_batches;

DROP FUNCTION etl_control.guard_etl_batch_update();

DROP TABLE etl_control.etl_change_log;
DROP TABLE etl_control.etl_record_state;
DROP TABLE etl_control.etl_checkpoints;
DROP TABLE etl_control.etl_watermarks;
DROP TABLE etl_control.etl_batches;

DROP SCHEMA etl_control;
