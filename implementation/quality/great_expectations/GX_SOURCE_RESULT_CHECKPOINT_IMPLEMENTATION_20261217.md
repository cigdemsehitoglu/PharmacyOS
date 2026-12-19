# PharmacyOS Great Expectations Source Result Checkpoints

Generated: 2026-12-17T19:05:01.057566+00:00

## Execution status

- Overall checkpoint status: PASS
- Existing Checkpoints rerun during recovery: NO
- Existing checkpoint CSV: preserved
- GX context object verification: PASS

## Implementation inventory

- Source groups: 5
- Expectation Suites: 5
- Validation Definitions: 5
- Checkpoints: 5
- Expectations per suite: 7
- Total expectations: 35

## Checkpoint results

| Source | Result rows | Expectations | Checkpoint | Status |
|---|---:|---:|---|---|
| FDA | 3 | 7 | `pharmacyos_fda_source_result_v1_checkpoint` | PASS |
| DAILYMED | 2 | 7 | `pharmacyos_dailymed_source_result_v1_checkpoint` | PASS |
| NPPES | 2 | 7 | `pharmacyos_nppes_source_result_v1_checkpoint` | PASS |
| RXCLASS | 2 | 7 | `pharmacyos_rxclass_source_result_v1_checkpoint` | PASS |
| RXNORM | 2 | 7 | `pharmacyos_rxnorm_source_result_v1_checkpoint` | PASS |

## GX context verification

- FDA: Data Asset, Batch Definition, Expectation Suite, Validation Definition, and Checkpoint verified.
- DAILYMED: Data Asset, Batch Definition, Expectation Suite, Validation Definition, and Checkpoint verified.
- NPPES: Data Asset, Batch Definition, Expectation Suite, Validation Definition, and Checkpoint verified.
- RXCLASS: Data Asset, Batch Definition, Expectation Suite, Validation Definition, and Checkpoint verified.
- RXNORM: Data Asset, Batch Definition, Expectation Suite, Validation Definition, and Checkpoint verified.

## Serialization recovery

The original Checkpoint runs completed and produced five PASS records in the execution summary CSV.

The first report export failed because the detailed CheckpointResult contained non-JSON-native dictionary keys. The recovery procedure verified the persisted GX context objects and rebuilt the summary JSON and Markdown reports without rerunning Checkpoints.

## Scope limitations

These Checkpoints validate existing SQL source-quality result records. They do not replace source SQL checks, Soda contracts, or dbt tests.

The three batch-level GX controls remain pending separate implementation.

## Change record

- PostgreSQL changes: NONE
- Source data changes: NONE
- Soda contracts modified: NO
- dbt tests modified: NO
- Existing GX source suites modified: NO
- GX context objects: VERIFIED
- Business thresholds: PENDING_APPROVAL
