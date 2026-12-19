# PharmacyOS

## Pharmaceutical Data Engineering & Intelligence Platform

[![Airflow DAG Runtime CI](https://github.com/cigdemsehitoglu/PharmacyOS/actions/workflows/airflow-dag-runtime-ci.yml/badge.svg)](https://github.com/cigdemsehitoglu/PharmacyOS/actions/workflows/airflow-dag-runtime-ci.yml)

**Portfolio project** demonstrating pharmaceutical data integration, PostgreSQL, Python ETL, data quality engineering, analytics engineering foundations, and business intelligence.

**Project status:** Five-source integration established · Advanced Data Quality assessed as `PASS_WITH_LIMITATIONS` · Native Power BI report created and opened · Pharmaceutical Intelligence Research planned, not started.

---

## Overview

PharmacyOS is a portfolio-oriented data platform that integrates public pharmaceutical and healthcare datasets, preserves source provenance, validates relationships, and prepares the data for reproducible analysis and reporting.

The project combines pharmaceutical domain knowledge with practical data engineering and analytics workflows. It is **not** a production pharmacy dispensing system, prescription-processing application, clinical decision-support tool, or operational pharmacy management product.

## Integrated data sources

| Source | Data domain | Integration scope |
|---|---|---|
| FDA openFDA / NDC | Listed drug products, ingredients, and packages | Integrated and reconciled within the configured source scope |
| DailyMed / SPL | Structured drug labels and product relationships | Integrated for the configured prescription and OTC categories |
| CMS NPPES | Pharmacy-related provider organizations and taxonomies | Configured pharmacy organization subset integrated |
| NLM RxNorm | Drug terminology, concepts, relationships, attributes, and NDC crosswalks | Six PostgreSQL tables integrated and verified |
| NLM RxClass | Drug classification catalogue and drug-to-class relationships | Catalogue integrated; membership retrieval limited to five sampled RxCUIs |

Source identifiers, data grains, provenance, and relationship evidence are retained to avoid treating unlike entities or inferred matches as equivalent.

## Platform snapshot

The recorded PostgreSQL development snapshot contains:

- **21 tables** across pharmaceutical reference data, provider data, and operational foundations.
- **8,040,494 stored rows** across tables with different data grains; this is not a count of unique products, drugs, or clinical entities.
- **16 populated tables** and **5 empty operational tables**.
- **112,753** pharmacy-related NPPES provider records in the configured subset.
- **83,087** RxNorm concepts and **2,600,961** RxNorm relationships.
- **22,667** RxClass catalogue records and **327** sampled membership records.

The five operational tables (`suppliers`, `stock_lots`, `inventory_movements`, `sales`, and `sale_items`) are empty. Real supplier, sales, demand, and inventory analytics are therefore not claimed.

## Data quality and engineering evidence

The Advanced Data Quality assessment is recorded as **`PASS_WITH_LIMITATIONS`**:

- Findings register: **12 PASS, 3 REVIEW, 0 FAIL**.
- Soda contracts: **7/7 PASS**.
- Great Expectations source-result checkpoints: **5/5 PASS**, covering 35 expectations across five sources.
- Great Expectations PostgreSQL batch checkpoints: **3/3 PASS**.
- Excel Quality Scorecard: nine worksheets; package and inspected worksheet structures verified.

The Great Expectations source report preserves checkpoint summaries and verified context objects, but not the original detailed checkpoint-result payload. Acceptance thresholds have not been formally approved; PASS results apply to the executed checks and their documented scope.

The dbt project has a parse-validated foundation with 21 source definitions, 21 staging model definitions, and 161 declared test definitions. A recorded run executed **25 dbt tests, all passing**. This does not establish that all 161 tests ran or that analytical models and marts have been built.

An Airflow DAG source and supporting runners/tests have been prepared. Static validation passed, but deployment to an Airflow runtime and end-to-end scheduler execution remain pending. Python remains responsible for source ETL; Airflow is intended to orchestrate workflows rather than duplicate transformations.

## Business intelligence

The native Power BI report is available at:

[Download the Power BI Dashboard](https://github.com/cigdemsehitoglu/PharmacyOS/raw/refs/heads/main/implementation/visualization/power_bi/PharmacyOS_Intelligence_Dashboard.v3.pbix)

The V3 package passed structural readability checks and opened in Power BI Desktop. It contains five report pages and 37 visual definitions:

1. Executive Overview
2. Database Intelligence
3. Source Integration
4. Data Quality
5. Provider Intelligence

The report is a portfolio deliverable, not evidence of a live-refresh production service. Metabase remains a planned future Pharmaceutical Intelligence portal and is not represented as deployed.


## Visual Gallery

### Database Architecture

[![PharmacyOS Database Architecture](reports/final/figures/pharmacyos_erd_overview.png)](reports/final/figures/pharmacyos_erd_overview.png)

### Power BI Dashboard

**1. Executive Overview**

[![Executive Overview](implementation/visualization/power_bi/screenshots/Executive%20Overview.png)](implementation/visualization/power_bi/screenshots/Executive%20Overview.png)

**2. Database Intelligence**

[![Database Intelligence](implementation/visualization/power_bi/screenshots/Database%20Intelligence.png)](implementation/visualization/power_bi/screenshots/Database%20Intelligence.png)

**3. Source Integration**

[![Source Integration](implementation/visualization/power_bi/screenshots/Source%20Integration.png)](implementation/visualization/power_bi/screenshots/Source%20Integration.png)

**4. Data Quality**

[![Data Quality](implementation/visualization/power_bi/screenshots/Data%20Quality.png)](implementation/visualization/power_bi/screenshots/Data%20Quality.png)

**5. Provider Intelligence**

[![Provider Intelligence](implementation/visualization/power_bi/screenshots/Provider%20Intelligence.png)](implementation/visualization/power_bi/screenshots/Provider%20Intelligence.png)

## Technology

**Python · Pandas · PostgreSQL · SQL · Soda · Great Expectations · dbt Core · Apache Airflow · pytest · Power BI Desktop · Jupyter Notebook · Git**

The architecture separates responsibilities: Python handles source extraction and loading; PostgreSQL stores relational data and enforces database integrity; Soda and Great Expectations validate defined data-quality expectations; dbt provides the analytics-engineering foundation; pytest tests Python logic; and Airflow is the planned workflow orchestrator.

## Current scope and limitations

- Advanced Data Quality remains `PASS_WITH_LIMITATIONS`; three review findings are retained and documented.
- RxClass membership coverage is a five-RxCUI sample, not complete membership coverage.
- NPPES integration covers a configured pharmacy organization subset, not the entire provider registry.
- Public product listings and identifier matches do not establish FDA approval, sales, market share, clinical equivalence, or current commercial availability.
- Pharmaceutical Intelligence Research remains **PLANNED — NOT STARTED**, pending formal phase-entry approval and release governance.
- Airflow runtime deployment, dbt model builds, PostgreSQL performance experiments, and the Metabase portal remain future work.

## Project direction

The next priorities are to finalize the portfolio release, preserve the documented quality limitations, complete remaining verification, and obtain explicit authorization before starting Pharmaceutical Intelligence Research. The goal is a reproducible, transparent pharmaceutical data platform whose claims are supported by traceable technical evidence.