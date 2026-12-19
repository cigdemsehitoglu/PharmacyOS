-- DESIGN DRAFT ONLY.
-- DO NOT EXECUTE AGAINST THE PHARMACYOS DATABASE WITHOUT APPROVAL.
-- Export control history and confirm that no batch or recovery is active.

DROP TABLE etl_control.etl_change_log;
DROP TABLE etl_control.etl_record_state;
DROP TABLE etl_control.etl_checkpoints;
DROP TABLE etl_control.etl_watermarks;
DROP TABLE etl_control.etl_batches;

DROP SCHEMA etl_control;
