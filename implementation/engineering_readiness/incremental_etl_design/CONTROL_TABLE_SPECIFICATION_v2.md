# PharmacyOS — ETL Control Table Specification v2

## 1. Design Scope

The ETL control schema is additive and isolated from the existing
PharmacyOS public schema.

Target schema: etl_control

Existing public tables, views, constraints, indexes and source records
must remain unchanged.

The control layer supports FDA, DailyMed, NPPES, RxNorm and RxClass.
The first source integration phase remains FDA, DailyMed and NPPES.

## 2. Control Tables

### etl_batches
One durable record per ETL execution.

Primary key:
- batch_id

Composite unique key:
- batch_id, source_name

Important fields:
- source_name
- source_version
- run_mode
- status
- source_uri
- source_checksum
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

Only one running batch per source is permitted.

A terminal batch is immutable. Its final status and completion timestamp
cannot be changed after the batch has completed.

### etl_watermarks
One current watermark per source and watermark type.

Primary key:
- source_name, watermark_type

Fields:
- watermark_value
- source_version
- updated_at
- last_successful_batch_id

The batch relationship is composite:
- last_successful_batch_id
- source_name

The referenced batch must belong to the same source.

Watermark advancement must use the approved database function and
must occur in the same transaction as the final successful batch
state transition.

The application must validate progression using the configured,
type-specific strategy before calling the database function.

The expected previous value provides optimistic concurrency protection.

### etl_checkpoints
Stores multiple restart positions per batch.

Primary key:
- batch_id, checkpoint_key

Composite foreign key:
- batch_id, source_name

Checkpoint writes must share the transaction with the corresponding
target data writes.

Failed or partial batches may retain committed checkpoints for recovery.

### etl_record_state
Stores the latest observed content hash per source record.

Primary key:
- source_name, entity_type, source_record_key

Fields:
- record_hash
- hash_algorithm
- canonicalization_version
- source_version
- last_seen_batch_id
- last_changed_batch_id
- last_seen_at

Both batch references must belong to the same source.

### etl_change_log
Stores change evidence.

Primary key:
- change_id

Unique key:
- batch_id, source_name, entity_type, source_record_key

Fields include:
- change_type
- old_hash
- new_hash
- detected_at

Allowed change types:
- new
- changed
- file_added
- file_changed
- file_removed
- removed_from_snapshot

A removed-from-snapshot event requires a verified complete snapshot.
It must not automatically delete an existing business record.

## 3. Composite Referential Integrity

The parent batch table exposes:
UNIQUE (batch_id, source_name)

All dependent batch relationships reference both columns.

This prevents an FDA control record from referencing an NPPES batch.

## 4. Successful Watermark Advancement

The database function:
etl_control.advance_watermark(...)

must:
1. Lock the source/watermark key.
2. Verify the actual batch exists.
3. Verify the batch belongs to the requested source.
4. Verify the batch status is success.
5. Verify the expected previous watermark value.
6. Apply the new watermark.
7. Return the resulting watermark row.

The function does not infer ordering for opaque source versions.
Application-level progression strategies remain authoritative.

Direct public execution and direct public DML privileges are revoked.
A deployment-specific ETL database role must receive only the required
permissions after its identity has been verified.

## 5. Transaction Boundaries

For the final successful batch:

1. Lock the batch row.
2. Update its status to success and set finished_at.
3. Call advance_watermark in the same transaction.
4. Commit both changes together.

If watermark advancement fails, the transaction must roll back.

Chunk-level target writes, record-state updates and checkpoint writes
must also share the same transaction.

## 6. Component Ownership

- PostgreSQL: constraints, foreign keys, concurrency and transactions.
- Soda: source contracts and source monitoring.
- dbt: transformed model tests.
- Great Expectations: batch and cross-source acceptance.
- pytest: Python control and transformation behavior.
- Airflow: scheduling and workflow dependencies.
- ETL control schema: batch, watermark, checkpoint and change evidence.

## 7. Current Status

DESIGN DRAFT ONLY.
NOT APPROVED FOR EXECUTION.
NOT APPLIED TO POSTGRESQL.
