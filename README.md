# PharmacyOS

## Pharmaceutical Data Engineering & Intelligence Platform

[![Airflow DAG Runtime CI](https://github.com/cigdemsehitoglu/PharmacyOS/actions/workflows/airflow-dag-runtime-ci.yml/badge.svg)](https://github.com/cigdemsehitoglu/PharmacyOS/actions/workflows/airflow-dag-runtime-ci.yml)

**Portfolio Project | Pharmaceutical Data Engineering · Analytics Engineering · PostgreSQL · Data Quality · Business Intelligence**

**Project Status:** Five-source integration established · Advanced Data Quality assessed as `PASS_WITH_LIMITATIONS` · dbt parsing passed (model execution pending) · Airflow DAG structural tests: 6/6 PASS (runtime deployment and end-to-end execution pending) · Operational demonstration data loaded · Native Power BI report created and opened.

---

## Overview

PharmacyOS is a portfolio-oriented pharmaceutical data engineering and intelligence platform. It integrates public pharmaceutical and healthcare datasets, preserves source provenance, validates relational structures, and supports reproducible analytical workflows.

The project combines pharmaceutical domain knowledge with practical data engineering, analytics engineering, data quality, and business intelligence capabilities.

It is not a production pharmacy dispensing system, prescription-processing application, clinical decision-support tool, or operational pharmacy management product.

Integrated Data Sources

Source

Data Domain

Integration Scope

FDA openFDA / NDC

Listed drug products, ingredients, and packages

Integrated and reconciled within the configured source scope

DailyMed / SPL

Structured drug labels and product relationships

Integrated for the configured prescription and OTC categories

CMS NPPES

Pharmacy-related provider organizations and taxonomies

Configured pharmacy organization subset integrated

NLM RxNorm

Drug terminology, concepts, relationships, attributes, and NDC crosswalks

Six PostgreSQL tables integrated and verified

NLM RxClass

Drug classification catalogue and drug-to-class relationships

Catalogue integrated; membership retrieval limited to five sampled RxCUIs

Source identifiers, data grains, provenance, and relationship evidence are retained to avoid treating unlike entities or inferred matches as equivalent.

Platform Snapshot

The PostgreSQL development environment contains:

21 tables across pharmaceutical reference data, provider data, and pharmacy operations.

Five operational tables populated with synthetic demonstration data.

112,753 pharmacy-related NPPES provider records in the configured subset.

83,087 RxNorm concepts.

2,600,961 RxNorm relationships.

22,667 RxClass catalogue records.

327 sampled RxClass membership records.

The five operational tables are:

suppliers

stock_lots

inventory_movements

sales

sale_items

Operational demonstration records are synthetic. They support database, workflow, and analytical demonstrations but must not be interpreted as real-world pharmacy sales, supplier transactions, demand, or inventory activity.

Data Quality and Engineering Evidence

The Advanced Data Quality assessment is recorded as PASS_WITH_LIMITATIONS:

Findings register: 12 PASS, 3 REVIEW, 0 FAIL.

Soda contracts: 7/7 PASS.

Great Expectations source-result checkpoints: 5/5 PASS, covering 35 expectations across five sources.

Great Expectations PostgreSQL batch checkpoints: 3/3 PASS.

Excel Quality Scorecard: nine worksheets; package and inspected worksheet structures verified.

The Great Expectations source report preserves checkpoint summaries and verified context objects, but not the original detailed checkpoint-result payload. Acceptance thresholds have not been formally approved; PASS results apply to the executed checks and their documented scope.

dbt Analytics Engineering

The dbt project includes:

21 source definitions.

21 staging model definitions.

161 declared test definitions.

Staging and downstream transformation structures.

Implemented analytical model and mart development.

dbt parsing has completed successfully. Database-connected model execution is pending. Declared test definitions and executed test results are treated separately; the number of declared tests does not imply that every test was executed in a single run.

Apache Airflow Orchestration

The project includes an Apache Airflow DAG and supporting workflow components. The DAG's structural test suite passes 6/6 checks. Runtime deployment and end-to-end pipeline execution remain pending.

Python is responsible for source extraction and loading. The intended architecture uses Airflow to orchestrate workflows rather than duplicate source transformation logic.

## Business Intelligence

The native PharmacyOS Power BI Dashboard is available for download:

[**Download the PharmacyOS Intelligence Dashboard**](https://github.com/cigdemsehitoglu/PharmacyOS/raw/refs/heads/main/implementation/visualization/power_bi/PharmacyOS_Intelligence_Dashboard.v3.pbix)

The interactive Power BI dashboard was opened and reviewed in Power BI Desktop. It contains five analytical report pages and 37 visual definitions:

1. Executive Overview
2. Database Intelligence
3. Source Integration
4. Data Quality
5. Provider Intelligence

The dashboard is a portfolio deliverable and is not represented as a continuously refreshed production reporting service.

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

Technology Stack

Python · Pandas · PostgreSQL · SQL · Soda · Great Expectations · dbt Core · Apache Airflow · pytest · Power BI Desktop · Jupyter Notebook · Git

The architecture separates responsibilities:

Python: Source extraction, transformation, and loading.

PostgreSQL: Relational storage, data integrity, and database constraints.

Soda: Source-level data contracts and monitoring.

Great Expectations: Expectation-based data validation.

dbt: Analytics engineering, transformation models, and model testing.

pytest: Python logic and application testing.

Apache Airflow: Workflow orchestration and scheduling.

Power BI: Pharmaceutical data analysis and business intelligence reporting.

Current Scope and Limitations

Advanced Data Quality remains PASS_WITH_LIMITATIONS; three review findings are retained and documented.

RxClass membership coverage is a five-RxCUI sample, not complete membership coverage.

NPPES integration covers a configured pharmacy organization subset, not the entire provider registry.

Operational demonstration data is synthetic and must not be interpreted as real commercial activity.

Public product listings and identifier matches do not establish FDA approval, sales, market share, clinical equivalence, or current commercial availability.

Power BI is a locally developed portfolio report and is not represented as a continuously refreshed production reporting service.

Metabase portal deployment and PostgreSQL performance experiments remain future development priorities.

Project Direction

PharmacyOS has progressed from exploratory data analysis and Advanced Data Quality assessment into pharmaceutical data modeling, data warehouse implementation, analytics engineering, workflow orchestration, and business intelligence.

The next priorities are final portfolio verification, documentation consistency, performance evaluation, and release preparation.

The goal is a reproducible, transparent pharmaceutical data platform whose technical claims are supported by traceable implementation and validation evidence.