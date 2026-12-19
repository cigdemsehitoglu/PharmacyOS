# PharmacyOS Great Expectations Policy Governance Review

Generated: 2026-12-17T16:13:13.656842+00:00

## 1. Input evidence

- Policy classification: `GX_CONTROL_POLICY_DESIGN_V5_20261217.csv`
- Final semantic audit: `GX_POLICY_FINAL_SEMANTIC_AUDIT_20261217.md`
- Controls: 62
- Baseline metrics: 59
- Additional batch controls: 3

## 2. Proposed framework ownership

| Proposed primary owner | Controls |
|---|---:|
| Great Expectations | 40 |
| Soda | 22 |

These assignments are proposals only. They require explicit review against existing Soda checks, dbt tests, and GX validations.

## 3. Policy family distribution

- `BATCH_VOLUME_DRIFT`: 1
- `COMPLETENESS_OR_PROPORTION`: 9
- `CROSS_SOURCE_COVERAGE`: 7
- `CROSS_SOURCE_ENTITY_CARDINALITY`: 1
- `DATA_QUALITY_EXCEPTION_MONITORING`: 2
- `DISTRIBUTION_DRIFT`: 5
- `DOMAIN_AND_METADATA_VALIDATION`: 8
- `METADATA_COMPLETENESS`: 3
- `SAMPLE_SCOPE_AND_METADATA`: 5
- `SOURCE_VOLUME`: 21

## 4. Ownership boundaries

- Soda: source-level contracts and source monitoring.
- dbt: transformed-model keys, not-null rules, relationships, and SQL model invariants.
- Great Expectations: batch volume drift, distribution monitoring, and cross-source analytical acceptance criteria.
- pytest: Python transformation and matching logic.

The existing Great Expectations source-quality suite and existing Soda checks must be inspected before creating duplicate expectations.

## 5. Required overlap reviews

- Soda overlap review required: 62 controls.
- dbt model-test overlap review: 3 batch controls.
- Existing GX source-quality suite: inspect its current 11 checks and confirm whether any proposed policy duplicates an existing objective.

## 6. Approval state

- Ownership: PENDING_REVIEW
- Metric grain: PENDING_CONFIRMATION
- Policy approval: PENDING_APPROVAL
- Threshold approval: PENDING_APPROVAL
- Severity policy: PENDING_APPROVAL
- Execution: NOT_IMPLEMENTED
- GX catalog activation: NOT AUTHORIZED
- Database changes: NONE

## 7. Next decision

Review the proposed owner for each control, reconcile existing checks and tests, confirm grain and metric definitions, and record explicit approval decisions. Only approved Great Expectations controls should proceed to suite, Validation Definition, and Checkpoint implementation.
