# PharmacyOS — Incremental ETL Architecture

## 1. Purpose

Introduce controlled incremental processing without changing existing
business tables, source contracts, or currently operating ETL behavior.

This design is additive. Existing full-load pipelines remain available
until each source integration has passed independent validation.

## 2. Target Architecture

SOURCE DATA
- FDA NDC
- DailyMed SPL
- CMS NPPES

CHANGE DETECTION
- Source release identification
- File-level SHA-256 comparison
- Deterministic record-level hashes
- New, changed, unchanged, and source-missing classification

INCREMENTAL ETL CONTROL
- Unique batch ID
- Source watermark
- Per-batch restart checkpoint
- Batch lifecycle and status

TRANSFORM AND LOAD
- Process new and changed records
- Preserve existing transformation rules
- Use existing database UPSERT behavior
- Avoid automatic deletion of existing business records

AUDIT AND RECONCILIATION
- Persisted batch history
- Error and rejected-record tracking
- Restart and recovery evidence
- Source-to-target count reconciliation
- Data quality validation

## 3. Non-Destructive Implementation Principles

1. Existing business tables are not redesigned by this initiative.
2. Existing source extraction and transformation behavior remains the fallback.
3. New control objects are isolated in a dedicated PostgreSQL schema.
4. No watermark advances before a batch has completed successfully.
5. A failed or partial batch cannot be treated as a successful source release.
6. Retrying a batch must be safe when existing UPSERT operations are idempotent.
7. Source records are never deleted solely because they are absent from a snapshot.
8. Existing Soda checks and contracts remain in place.
9. dbt tests continue to validate transformed models.
10. Great Expectations validates batches and cross-source acceptance.
11. Airflow schedules and coordinates workflows; it does not replace ETL controls.
12. pytest validates Python transformation and control logic.

## 4. Source-Specific Strategy

### FDA

Current evidence indicates full-source JSON streaming and batch UPSERT
processing. No source-level incremental cursor or reliable delta endpoint
has been established.

Initial strategy:
- Identify the source release or downloaded snapshot.
- Read and stream the complete source when required.
- Calculate deterministic hashes using stable source record keys.
- Classify records as new, changed, or unchanged.
- Transform and load only new and changed records where safe.
- Retain full-refresh execution as a fallback.

This is snapshot comparison, not source-level incremental extraction.

### DailyMed

Current implementation processes members of a downloaded ZIP archive.
The existing implementation reads selected archive members in full.

Proposed strategy:
- Identify each archive release.
- Build a manifest of member paths and SHA-256 hashes.
- Compare the new manifest with the last successfully processed manifest.
- Process new and changed members.
- Record removed members for reconciliation.
- Do not delete business records automatically.

File-level incremental processing is feasible if the archive comparison
and source completeness checks are validated.

### NPPES

Current implementation uses a monthly full V2 archive and chunked CSV
processing. No source-level delta feed has been established.

Initial strategy:
- Identify the monthly release and archive checksum.
- Stream the full snapshot in chunks.
- Compute stable hashes at the appropriate provider and taxonomy grains.
- Load new and changed records.
- Record unchanged and rejected counts.
- Reconcile the source snapshot before advancing the watermark.

This remains full-snapshot extraction with record-level change detection.

## 5. Control Flow

1. Discover and identify the source release.
2. Create a unique ETL batch with status running.
3. Acquire a source-level concurrency lock.
4. Read the previous successful watermark and checkpoint.
5. Extract source data using the approved source strategy.
6. Calculate file and record hashes.
7. Classify new and changed records.
8. Transform and load records using idempotent operations.
9. Save a checkpoint in the same transaction as its corresponding
   committed processing unit.
10. Reconcile counts and run required quality checks.
11. In one final transaction, mark the batch successful and advance
    the watermark.
12. Write the corresponding audit event.

If processing fails:
- Preserve the original error.
- Mark the batch failed or partial as appropriate.
- Do not advance its watermark.
- Retain valid committed checkpoints.
- Retry only through an explicit recovery procedure.

## 6. Transaction and Recovery Rules

Chunk-level commits may be used to avoid a single oversized transaction.

A checkpoint must never claim that a processing unit is complete unless
the corresponding target writes are committed.

The checkpoint and target writes must share the same database transaction.

The final successful batch status and watermark advancement must be
committed atomically.

A retry must be idempotent. Existing UPSERT keys and transformation
behavior must be verified before enabling restart recovery.

## 7. Hashing Rules

Use SHA-256 over deterministic canonical representations.

Canonicalization must define:
- Stable field ordering
- Unicode handling
- Null representation
- Decimal and numeric representation
- Date and timestamp representation
- Excluded volatile fields
- Canonicalization version

Store the hash algorithm and canonicalization version with record state.
A change in canonicalization rules must be versioned to avoid unexplained
false-positive changes.

## 8. Audit Integration

The existing `src/etl/common/audit.py` JSONL audit mechanism is retained.

The integration must be backward-compatible and add optional metadata:
- batch_id
- source_version
- run_mode
- watermark_before
- watermark_after
- records_new
- records_changed
- records_unchanged
- records_loaded
- records_rejected

The database batch history becomes the durable control record.
The existing JSONL file remains a complementary operational audit log.

Pipeline integration must not mask the original ETL exception when
audit logging also fails.

## 9. Implementation Boundaries

The first implementation sequence is:

1. Review and approve architecture and migration design.
2. Refine common ETL control modules.
3. Test migrations in an isolated database.
4. Integrate FDA independently.
5. Integrate DailyMed independently.
6. Integrate NPPES independently.
7. Validate recovery and audit behavior.
8. Perform final incremental-loading acceptance tests.

No production integration is implied by this design document.
