# PharmacyOS Pharmaceutical Data Modeling Charter

**Version:** 1.0
**Status:** Preparation draft
**Workstream:** Pharmaceutical Data Modeling
**Architecture:** Staging -> Intermediate -> Core -> Marts

## 1. Purpose

Define a governed, traceable and testable analytical data model for PharmacyOS.
The model must preserve source-level evidence, distinguish existing physical
structures from proposed logical entities, and support reproducible analytical
transformations.

## 2. Scope

The modeling scope includes:

- FDA drug products and packages.
- Product ingredient and strength associations.
- DailyMed SPL labels and product-label relationships.
- FDA and DailyMed relationship evidence.
- RxNorm concepts, atoms, attributes, relationships and NDC assertions.
- FDA package to RxNorm NDC reconciliation.
- CMS NPPES providers and provider taxonomy associations.
- RxClass classification data, subject to source coverage assessment.
- Supplier master data, kept distinct from manufacturer identity.
- Future pharmacy operational analytics, subject to separate source and
  transactional design validation.

## 3. Architecture

### Source layer

Existing source tables and source identifiers are preserved. Source semantics
must not be silently changed.

### Staging layer

Source-specific models standardize types, names, dates, identifiers and
metadata while preserving source meaning and provenance.

Staging views are the default initial materialization candidate.

### Intermediate layer

Intermediate models prepare reusable relationships and transformations,
including product-package relationships, ingredient associations, DailyMed
evidence, RxNorm package matches, ingredient candidates and provider taxonomy
relationships.

Views are the initial default. Table or incremental materialization requires
measured performance justification.

### Core layer

Core models provide reusable business entities and relationship bridges.
Canonical ingredient identity remains blocked until source mappings and
identity rules have been reviewed and approved.

### Marts layer

Initial analytical mart candidates:

- mart_product_360
- mart_product_composition
- mart_ndc_reconciliation
- mart_dailymed_label_coverage
- mart_rxnorm_terminology
- mart_provider_directory
- mart_source_quality
- rxclass_classification_mart
- pharmacy_operations_mart (future scope)

Mart grain and measures must be defined before implementation.

## 4. Modeling principles

1. Preserve source identifiers and provenance.
2. Distinguish drug products from packages.
3. Distinguish source ingredient names from canonical ingredient concepts.
4. Distinguish manufacturers from suppliers.
5. Preserve raw NDC values alongside normalized representations.
6. Record normalization rules and versions.
7. Distinguish SPL labels from label versions and product-label evidence.
8. Do not interpret a source assertion as clinical confirmation.
9. Preserve combination-product ingredient associations.
10. Make transformations reproducible and auditable.
11. Avoid destructive changes to existing source data.
12. Do not introduce physical structures without reviewed design and approval.

## 5. Relationship and evidence statuses

Candidate logical statuses include:

- DIRECT_SOURCE_ASSERTION
- CONFIRMED
- CANDIDATE
- AMBIGUOUS
- UNMATCHED
- REJECTED
- SUPERSEDED

These are proposed logical classifications, not confirmation that matching
physical database columns or tables already exist.

## 6. Data quality ownership

| Control area | Primary owner |
|---|---|
| Source contracts and source-level scans | Soda |
| Transformed model and relationship tests | dbt tests |
| Batch expectations and expectation validation | Great Expectations |
| Python transformation and matching logic | pytest |
| Physical database constraints | PostgreSQL |

Avoid duplicating identical checks across tools unless an independent control
or execution boundary justifies the duplication.

## 7. Orchestration

Apache Airflow is the proposed workflow orchestrator. DAGs may coordinate
source ingestion, staging, validation, dbt execution, mart publication and
reporting. Scheduling, retries, dependencies, logging and failure handling
must be designed and tested.

## 8. Reporting deliverables

- PostgreSQL analytical structures and ERDs.
- dbt model documentation and lineage.
- Great Expectations validation results and Data Docs where appropriate.
- Soda scan results.
- Airflow DAGs, execution logs and operational monitoring.
- HTML dashboard.
- Excel quality scorecard.
- Power BI data model, dashboards and tested reports.
- Technical documentation and final handoff report.

## 9. Known design gaps

- Canonical ingredient identity and source mappings.
- NDC raw, segmented and normalized identity with rule versioning.
- Manufacturer organization identity and roles.
- Supplier source feed and master-data ownership.
- DailyMed relationship evidence and provenance.
- Combination-product ingredient identity, strength and coverage.
- RxNorm relationship endpoint integrity.
- NPPES primary taxonomy validation.
- RxClass source coverage and integration.
- Implementation of staging, intermediate, core and mart transformations.

## 10. Implementation governance

Existing PostgreSQL tables, source records, ETL processes and V1/V2 design
artifacts must be preserved.

The initial implementation sequence is:

1. Complete and review modeling preparation documents.
2. Perform read-only metadata inspection of the existing 21 database tables.
3. Reconcile the logical model against actual database metadata.
4. Finalize conceptual, logical and physical ERDs.
5. Prepare dbt, quality, orchestration and migration implementation plans.
6. Review migration scripts and rollback procedures.
7. Apply approved changes in controlled stages.
8. Execute validation and regression tests.
9. Publish reporting and portfolio deliverables.

## 11. Non-goals of this preparation document

This charter does not itself create database objects, execute migrations,
run dbt, execute ETL, or modify source records.

Physical data types, nullability, constraints and final key definitions must
be confirmed against the read-only database baseline before implementation.

## 12. Approval gates

Database schema changes, migrations, dbt implementation and ETL changes must
be handled as explicit implementation steps with documented review,
validation and rollback plans.
