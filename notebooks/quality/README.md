# PharmacyOS — Advanced Data Quality

## 1. Purpose

The Advanced Data Quality module establishes a systematic, repeatable, and auditable data quality framework for the PharmacyOS pharmaceutical data platform.

The framework uses **Soda Core 4 with PostgreSQL integration** to evaluate the reliability, consistency, completeness, and structural integrity of the datasets.

The objective is to identify data quality issues before using the datasets for analytics, reporting, and downstream intelligence workflows.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Database | PostgreSQL 17 |
| Data Quality Framework | Soda Core 4.34.0 |
| PostgreSQL Integration | soda-postgres 4.34.0 |
| Database Driver | psycopg 3.3.10 |
| Quality Environment | `.venv-soda` |
| Python Version | 3.12.16 |
| Analysis Environment | Jupyter Notebook |

Soda is installed in a separate virtual environment to avoid modifying the main PharmacyOS Python environment.

## 3. Data Quality Scope

The quality assessment will cover the following areas.

### 3.1 Primary Key Integrity
- Identify duplicate primary key values.
- Verify primary key completeness.
- Check whether expected identifiers are unique.
- Identify records with missing identifiers.

### 3.2 Foreign Key and Relationship Integrity
- Validate relationships between products, ingredients, and packages.
- Identify orphan records.
- Detect references to nonexistent parent records.
- Evaluate relationship consistency across related tables.

### 3.3 Null and Missing Value Analysis
- Measure missing values in important columns.
- Identify fields with unexpectedly high null rates.
- Distinguish optional fields from required fields.
- Evaluate completeness of critical identifiers and attributes.

### 3.4 Duplicate Analysis
- Identify exact duplicate records.
- Detect potential duplicates based on business identifiers.
- Evaluate duplicate product, ingredient, and package records.
- Distinguish legitimate one-to-many relationships from duplicate data.

### 3.5 FDA Dataset Quality
- Evaluate product record completeness.
- Validate product identifiers.
- Check ingredient-to-product relationships.
- Check package-to-product relationships.
- Identify inconsistent or unmatched records.

### 3.6 DailyMed Reconciliation
- Evaluate DailyMed label completeness.
- Validate label-to-product associations.
- Identify labels without matching product records.
- Identify products without available label associations.
- Measure reconciliation coverage.

### 3.7 NPPES Dataset Quality
- Evaluate provider record completeness.
- Validate provider identifiers.
- Check provider-to-taxonomy relationships.
- Identify missing or inconsistent taxonomy records.
- Assess source-specific data limitations.

**Important:** NPPES provider records and FDA pharmaceutical product records are separate datasets. A direct provider-to-product relationship will not be assumed without a verified relationship source.

## 4. Soda Implementation Strategy

Soda will be used to define and execute repeatable data quality checks.

The implementation will follow these stages:

1. Inspect the existing PostgreSQL schema.
2. Identify the actual table and column definitions.
3. Configure a secure Soda PostgreSQL data source.
4. Define data quality contracts and checks.
5. Execute read-only quality evaluations.
6. Review failed and warning checks.
7. Investigate root causes.
8. Export quality results.
9. Generate a consolidated quality report.

All checks will be based on the actual database schema and verified source relationships.

## 5. Planned Quality Outputs

The following outputs are planned:

| Output | Purpose |
|---|---|
| Quality Summary | Overall quality assessment |
| Primary Key Report | Identifier uniqueness and completeness |
| Foreign Key Report | Relationship integrity |
| Null Analysis | Missing-value distribution |
| Duplicate Analysis | Duplicate record assessment |
| FDA Reconciliation | FDA dataset consistency |
| DailyMed Reconciliation | Label and product coverage |
| NPPES Quality Report | Provider and taxonomy integrity |
| Quality Scorecard | Consolidated quality indicators |
| Issue Register | Documented quality problems |

Reports and exported tables will be stored under:

`reports/quality/`

## 6. Planned Directory Structure

```text
notebooks/
└── quality/
    ├── 00_advanced_data_quality.ipynb
    └── README.md

reports/
└── quality/
    ├── tables/
    ├── figures/
    └── reconciliation/

.venv-soda/
```

The main notebook will coordinate the quality assessment workflow. Additional notebooks may be introduced only when the scope and need are established.

## 7. Quality Assessment Principles

The implementation will follow these principles:

- No assumptions about database relationships without schema verification.
- No modification or deletion of production records during quality assessment.
- Read-only database access for initial quality scans.
- No exposure of database credentials in notebooks or reports.
- No automatic classification of legitimate one-to-many relationships as duplicates.
- No unsupported claims about FDA approval or provider licensure.
- Every quality result must be traceable to a defined check and its underlying dataset.

## 8. Expected Outcome

The final outcome will be a documented and repeatable data quality framework that provides:

- Visibility into database integrity.
- Evidence-based quality measurements.
- Identification of missing, duplicate, and inconsistent records.
- Reconciliation insights across FDA, DailyMed, and NPPES datasets.
- A consolidated view of data quality issues.
- A reliable foundation for future PharmacyOS analytics and intelligence features.

## 9. Current Implementation Status

| Component | Status |
|---|---|
| PostgreSQL database | Existing |
| Main Python environment | Existing |
| Separate Soda environment | Installed |
| Soda Core 4.34.0 | Installed |
| Soda PostgreSQL integration | Installed |
| Soda CLI | Verified |
| Database source configuration | Pending |
| Schema inspection | Pending |
| Quality contracts | Pending |
| Quality scans | Pending |
| Quality reports | Pending |

**Current status:** Environment setup is complete. Database configuration, schema discovery, and quality check implementation are the next steps.