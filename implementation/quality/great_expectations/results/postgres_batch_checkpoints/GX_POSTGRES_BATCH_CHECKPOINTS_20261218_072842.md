# PharmacyOS PostgreSQL Batch Checkpoint Results

- Timestamp UTC: 2026-12-18T07:28:49.420247+00:00
- GX version: 1.25.0
- Overall status: PASS
- Checkpoints executed: 3
- Passed: 3
- Non-pass: 0

| Model | Checkpoint | Result |
|---|---|---|
| RXNORM | pharmacyos_rxnorm_package_batch_v1_checkpoint | PASS |
| DAILYMED | pharmacyos_dailymed_label_product_batch_v1_checkpoint | PASS |
| RXCLASS | pharmacyos_rxclass_membership_batch_v1_checkpoint | PASS |

## Policy boundaries

- Controls validate row preservation and model key integrity.
- RxClass controls also validate required sample and version metadata.
- No source volume or distribution baseline thresholds were activated.
- Existing pandas Checkpoints and Suites were not overwritten.
- PostgreSQL was accessed with read-only transactions.
