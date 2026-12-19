# PharmacyOS Incremental ETL Design

## Status
DESIGN — NOT IMPLEMENTED

## Objective
Design a reliable, restartable, auditable ETL control framework
for FDA, DailyMed, and NPPES source integrations.

## Scope
- Watermark management
- Source change detection
- Incremental extraction where supported
- Batch identification
- Durable restart checkpoints
- ETL audit integration
- Failure recovery
- Data reconciliation

## Architecture

1. Source discovery
2. Source version identification
3. Change detection
4. Batch creation
5. Extraction
6. Transformation
7. Database loading
8. Checkpoint persistence
9. Audit recording
10. Reconciliation

## Source-Specific Strategy

### FDA
- Preserve full-source streaming capability.
- Identify changed records using stable source identifiers
  and content hashes where feasible.
- Load new and changed records through UPSERT.
- Do not claim source-level incremental extraction
  unless the source provides a usable delta mechanism.

### DailyMed
- Track source archive and file identities.
- Compare file checksums and source versions.
- Process new or changed archive members where feasible.
- Preserve label and product relationship integrity.

### NPPES
- Track CMS release identity and archive checksum.
- Reuse verified local archives.
- Detect release changes before processing.
- Support record-level change detection where feasible.
- Do not assume that a full CMS snapshot is a delta feed.

## Control Components

| Component | Responsibility |
|---|---|
| batch_manager.py | Batch identity and execution state |
| watermark_manager.py | Source progress and version tracking |
| change_detector.py | File and record change detection |
| checkpoint_manager.py | Restart and recovery state |
| audit.py | ETL execution history |

## Proposed Control Tables

### etl_batches
- batch_id
- source_name
- source_version
- source_file
- status
- started_at
- completed_at
- records_read
- records_inserted
- records_updated
- records_rejected
- error_message

### etl_watermarks
- source_name
- watermark_type
- watermark_value
- source_version
- updated_at
- last_successful_batch_id

### etl_checkpoints
- checkpoint_id
- batch_id
- source_name
- checkpoint_key
- checkpoint_value
- status
- updated_at

### etl_change_log
- batch_id
- source_name
- record_key
- change_type
- content_hash
- detected_at

## Reliability Requirements

- A failed batch must not advance the successful watermark.
- Checkpoints must be persisted only after the corresponding
  processing unit is safely committed.
- Reprocessing a completed unit must not create duplicate records.
- Batch status must distinguish running, success, failed,
  and partial execution.
- Recovery must be deterministic and auditable.
- Source deletion must not be inferred from absence in a partial feed.

## Transaction and Recovery Strategy

- Keep data changes and checkpoint advancement transactionally
  coordinated wherever possible.
- Use stable source keys and idempotent UPSERT operations.
- Record errors and failed batch status.
- Resume only from a verified checkpoint.
- Reconcile source and target counts after processing.

## Testing Requirements

- New record detection
- Changed record detection
- Unchanged record detection
- Duplicate batch prevention
- Failed batch recovery
- Checkpoint consistency
- Watermark advancement after success only
- Audit record creation
- Source-to-target reconciliation

## Implementation Safety

This document is a design artifact only.

No database changes, ETL execution, source-code modifications,
or production migrations are authorized by this document.
