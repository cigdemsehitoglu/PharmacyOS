# PharmacyOS — ETL Control Table Specification

## 1. Design Decision

All new control tables belong to a dedicated PostgreSQL schema:

`etl_control`

The existing `public` schema and its business tables remain unchanged.

## 2. Proposed Tables

### 2.1 etl_control.etl_batches

Purpose: one durable record per ETL execution.

Important fields:
- batch_id: UUID primary key
- source_name: FDA, DailyMed, NPPES, RxNorm, or RxClass
- source_version: source release identifier
- run_mode: full_snapshot, snapshot_compare, file_delta, or retry
- status: running, success, failed, or partial
- source_uri: source archive or logical source identifier
- source_checksum: SHA-256 checksum when available
- records_read
- records_new
- records_changed
- records_unchanged
- records_loaded
- records_rejected
- started_at
- finished_at
- error_message
- code_version
- configuration_hash

Rules:
- batch_id is generated once per run.
- A source cannot have two simultaneous running batches.
- A terminal batch must have a finished_at value.
- Failed and partial batches do not advance source watermarks.

### 2.2 etl_control.etl_watermarks

Purpose: retain the last successfully processed source position.

Logical key:
- source_name
- watermark_type

Important fields:
- watermark_value
- source_version
- updated_at
- last_successful_batch_id

Rules:
- Watermarks may advance only after successful processing.
- The associated batch must belong to the same source.
- Source-specific comparison logic must prevent watermark regression.
- Full-snapshot releases must not be interpreted as record-level cursors.

### 2.3 etl_control.etl_checkpoints

Purpose: retain restart positions within a batch.

Logical key:
- batch_id
- checkpoint_key

Important fields:
- source_name
- checkpoint_value (JSONB)
- status
- updated_at

Rules:
- Checkpoints are associated with a specific batch.
- A checkpoint represents a committed processing unit.
- Checkpoint persistence must share the transaction of its target writes.
- Failed batches may retain completed checkpoints for controlled retry.
- A checkpoint does not independently authorize watermark advancement.

### 2.4 etl_control.etl_record_state

Purpose: store the latest successfully observed hash for each source record.

Logical key:
- source_name
- entity_type
- source_record_key

Important fields:
- record_hash
- hash_algorithm
- canonicalization_version
- source_version
- last_seen_batch_id
- last_changed_batch_id
- last_seen_at

Rules:
- Store hashes and identifiers, not complete source payloads.
- Use a stable source key at the correct entity grain.
- Do not update the authoritative record state from an unsuccessful batch.
- File-level state can use entity_type = source_file.

### 2.5 etl_control.etl_change_log

Purpose: retain record- and file-level change evidence.

Important fields:
- change_id
- batch_id
- source_name
- entity_type
- source_record_key
- change_type
- old_hash
- new_hash
- detected_at

Change types:
- new
- changed
- file_added
- file_changed
- file_removed
- removed_from_snapshot

Rules:
- Do not store complete source records in this log.
- Avoid logging every unchanged record by default; retain aggregate counts
  in the batch counters.
- A removed-from-snapshot event requires a verified complete snapshot.
- A change event does not automatically delete or deactivate a business row.

## 3. Relationships

- etl_watermarks.last_successful_batch_id references etl_batches.batch_id.
- etl_checkpoints.batch_id references etl_batches.batch_id.
- etl_record_state.last_seen_batch_id references etl_batches.batch_id.
- etl_record_state.last_changed_batch_id references etl_batches.batch_id.
- etl_change_log.batch_id references etl_batches.batch_id.

## 4. Index Strategy

Proposed indexes:
- etl_batches(source_name, started_at DESC)
- etl_batches(status, started_at DESC)
- Partial unique index on etl_batches(source_name) where status = running
- etl_checkpoints(source_name, updated_at DESC)
- etl_record_state(last_seen_batch_id)
- etl_change_log(batch_id)
- etl_change_log(source_name, entity_type, source_record_key)

Primary keys and unique constraints provide the remaining lookup guarantees.

## 5. Data Retention

Initial policy:
- Retain batch history and failed-run evidence.
- Retain current record state.
- Retain change history subject to an approved retention policy.
- Do not purge control records while an active recovery depends on them.
- Evaluate partitioning only after measuring actual change-log volume.

## 6. Ownership

PostgreSQL constraints:
- Referential integrity and control-table constraints.

Soda:
- Source contracts and source monitoring.

dbt:
- Transformed model tests and model-level relationships.

Great Expectations:
- Batch-level and cross-source validation.

pytest:
- Python hashing, extraction, transformation, and recovery logic.

Airflow:
- Scheduling, task dependencies, and workflow execution.

ETL control tables:
- Batch identity, watermarks, checkpoints, and change evidence.

## 7. Security

- Grant the ETL application role access only to the required control schema.
- Do not store credentials or secrets in control tables.
- Avoid storing raw source payloads in audit tables.
- Keep source access credentials in the existing approved configuration
  mechanism.
