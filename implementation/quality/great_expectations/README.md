# PharmacyOS - Great Expectations

## 1. Purpose

Great Expectations (GX) is used in PharmacyOS as an independent
data validation framework for batch-level quality assessment.
It helps assess whether incoming pharmaceutical reference data
and analytical datasets meet defined quality and acceptance criteria.

The purpose of this component is to detect unexpected data changes,
monitor dataset distributions, and validate selected cross-source
quality indicators.

PharmacyOS is a pharmaceutical data engineering and analytics
platform. This component is not used for prescription dispensing,
clinical decision-making, or patient treatment.

## 2. Why Great Expectations is used

PharmacyOS integrates multiple pharmaceutical and healthcare
reference datasets. Changes in source releases, data volumes,
attribute distributions, and cross-source coverage can affect
analytical reliability.

Great Expectations provides a structured way to define, execute,
and document these batch-level validation rules.

## 3. Main use cases

Initial validation areas include:

- **Source volume monitoring:** detect unexpected row-count changes
  between source releases or ingestion batches.
- **Distribution monitoring:** assess changes in selected fields,
  categories, and completeness distributions.
- **FDA NDC data:** monitor product and package data volume and
  selected source-quality indicators.
- **DailyMed:** assess label-link coverage, NDC evidence, and
  snapshot-level coverage indicators.
- **RxNorm:** monitor concept, atom, attribute, and relationship
  coverage across source releases.
- **NPPES:** monitor provider taxonomy distributions and primary
  taxonomy coverage without inferring missing primary associations.
- **RxClass:** monitor available class and membership coverage
  while distinguishing samples from complete source coverage.
- **Analytical marts:** monitor selected batch-level volume and
  distribution changes in deployed analytical views.

Expectations must reflect known source limitations and approved
baselines. A known data gap must not automatically be treated as
a source failure.

## 4. Responsibilities within PharmacyOS

| Component | Responsibility |
|---|---|
| PostgreSQL | Physical constraints and database integrity |
| Soda | Source-level contracts and monitoring |
| dbt tests | Transformed model keys, nulls, relationships, and invariants |
| Great Expectations | Batch-level acceptance, volume, distribution, and selected cross-source validation |
| pytest | Python transformation and utility logic |

GX complements these components. It does not replace existing
Soda contracts or duplicate dbt model tests without a distinct
validation purpose.

## 5. Execution design

The planned GX workflow consists of:

1. PostgreSQL or approved batch data source.
2. Data assets and batch definitions.
3. Expectation suites.
4. Validation definitions.
5. Checkpoints and validation execution.
6. Validation results and audit reports.

Database access will use environment-based credentials and a
read-only connection for validation workloads.
Secrets must never be stored in this directory or committed to Git.

Apache Airflow may orchestrate GX validations after the orchestration
environment is available and deployment has been approved.

## 6. Project structure

The Great Expectations implementation is organized into the following component areas:

```text
implementation/
└── quality/
    ├── great_expectations/
    │   ├── checkpoints/
    │   ├── config/
    │   ├── expectations/
    │   ├── logs/
    │   ├── plugins/
    │   ├── results/
    │   ├── runtime/
    │   │   ├── bootstrap.py
    │   │   ├── profile_source_schema.py
    │   │   ├── run_source_quality.py
    │   │   └── verify_existing_context.py
    │   ├── expectation_catalog.yml
    │   ├── requirements.txt
    │   └── README.md
    └── gx/
        └── great_expectations.yml
```

The great_expectations directory contains PharmacyOS-specific runtime scripts, documentation, result artifacts, and supporting component directories.

The separate quality/gx directory is the framework-managed File Data Context. Its configuration is intentionally kept outside the component documentation and runtime directory.

## 7. Current implementation status

### Environment

- Great Expectations version: `1.25.0`.
- Python runtime: isolated Python `3.12.16` environment.
- Dependency validation: passed.
- PostgreSQL Data Source: configured as `pharmacyos_postgres`.
- File Data Context: initialized and persisted under `implementation/quality/gx/`.
- Database connection: verified with read-only transaction settings.

### Source schema profiling

The source schema profiling run completed successfully.

- Source tables profiled: `21`.
- Source columns profiled: `223`.
- Schema profile artifacts: CSV and Markdown.
- Database and source data modifications: none.

### Source quality validation

The first source quality suite completed successfully.

| Metric | Result |
|---|---:|
| SQL source checks executed | 11 |
| PASS | 10 |
| REVIEW | 1 |
| FAIL | 0 |

The single REVIEW result is `DAILYMED_MISSING_TITLES`, with 19 records containing missing or blank titles. This is a documented source-data limitation and was not silently converted into a PASS.

`RXNORM_CROSSWALK_MISSING_NORMALIZED_NDC` is configured with REVIEW severity, but its observed value was zero; its actual check status was therefore PASS.

The GX validation evaluates whether the SQL check results belong to the accepted status set (`PASS`, `REVIEW`). Individual check outcomes are also exported separately for review.

### Expectation catalog and implementation boundary

The expectation catalog is maintained in `expectation_catalog.yml`.

- Catalog version: `1`.
- Catalog status: `DESIGN_ONLY`.
- Catalog owner: `great_expectations`.
- Planned expectation families include batch-volume monitoring, distribution monitoring, and cross-source analytical acceptance criteria.
- Baselines and thresholds remain pending approval.
- Catalog entries marked `NOT_IMPLEMENTED` are design specifications, not executed validations.

The currently executed source quality checks are implemented separately in `runtime/run_source_quality.py`. They must not be confused with the planned catalog expectations.

Implementation will proceed only after the relevant analytical baselines, thresholds, assets, and acceptance criteria have been reviewed and approved.

### Generated evidence

The results directory contains:

- Connection smoke validation JSON reports.
- Source quality validation JSON reports.
- Individual source check results in CSV, JSON, and Markdown formats.
- Source schema profile CSV and Markdown reports.

The latest source quality check summary is:

`GX_SOURCE_QUALITY_CHECKS_20261217_124132.md`

### Scope and limitations

- The initial source quality implementation contains 11 SQL-based checks and one GX column-set expectation.
- Individual SQL check outcomes are reported as separate evidence artifacts.
- Additional expectation suites for volume, distributions, and analytical models remain future work.
- Existing Soda checks remain a separate source monitoring layer.
- Airflow orchestration has not yet been deployed or executed.
- The current implementation has not been presented as a complete end-to-end orchestration workflow.


### Automated tests and implementation audit

The automated test suite completed successfully in the isolated GX environment.

- Python: `3.12.16`.
- Great Expectations: `1.25.0`.
- pytest: `9.2.0`.
- Result: **16 passed, 0 failed, 0 errors, 0 skipped**.
- Execution time: `4.75 seconds` in the verified test run.
- Test groups: bootstrap `8/8`, schema profile `4/4`, source quality `4/4`.
- Database behavior: mocked connections and static schema checks; no live PostgreSQL integration test was performed.
- Evidence: JUnit XML, execution log, and JSON summary are stored in `results/`.

See `GX_IMPLEMENTATION_AUDIT.md` for scope, findings, evidence, and limitations.

The overall implementation status remains `PASS_WITH_LIMITATIONS`.
The expectation catalog remains `DESIGN_ONLY`; its planned batch checks are not executed validations.
Checkpoint implementation and approved baseline policies remain outstanding.
## 8. Design principles

- Preserve existing Soda contracts.
- Avoid duplicating dbt tests.
- Use evidence-based expectations and approved baselines.
- Distinguish missing data from invalid data.
- Distinguish stratified samples from complete source coverage.
- Preserve source limitations in validation results.
- Keep validation execution reproducible and auditable.
- Do not modify source records during validation.

---

**Project:** PharmacyOS

**Component:** Data Quality Engineering

**Framework:** Great Expectations
