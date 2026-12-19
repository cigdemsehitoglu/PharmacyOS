# Pharmaceutical Intelligence Research

**Project:** PharmacyOS
**Workstream:** Pharmaceutical Intelligence Research
**Platform:** Pharmaceutical Data Engineering & Intelligence Platform
**Status:** IMPLEMENTATION IN PROGRESS — CONTROLLED DEVELOPMENT
**Primary Database:** PostgreSQL
**Data Integration:** Python
**Analytics Engineering:** dbt Core
**Workflow Orchestration:** Apache Airflow
**Data Quality:** PostgreSQL Constraints + Soda + Great Expectations + dbt Tests + pytest
**Business Intelligence:** Power BI (Primary) + HTML Dashboard (Portable Snapshot) + Metabase (Future Optional)
**Database Performance:** PostgreSQL EXPLAIN, pg_stat_statements, indexing and query optimization
**Development & Automation:** Git, GitHub Actions, SQLFluff, pytest and Docker Compose

---

# 1. Executive Overview

The Pharmaceutical Intelligence Research workstream extends the PharmacyOS data platform beyond source integration and data quality validation into analytical modeling, pharmaceutical domain intelligence, workflow orchestration, database performance engineering, and interactive data exploration.

The objective is to transform integrated pharmaceutical and operational data into a documented, tested, reusable, and query-efficient analytical environment.

The workstream uses PostgreSQL as its analytical database, dbt as its SQL transformation framework, and Apache Airflow as its workflow orchestration platform. Power BI is the primary executive and data quality reporting interface, supported by a portable HTML dashboard snapshot. Metabase remains a future optional interface for interactive SQL exploration and is not considered a deployed project component.

Python will continue to handle source extraction, parsing, transformation, and data loading. PostgreSQL constraints will enforce database-level integrity, Soda will retain source-level contracts and monitoring, Great Expectations will perform expectation-based batch validation, dbt tests will validate analytical models, and pytest will cover Python application logic. Apache Airflow will coordinate these established components without duplicating their transformation or validation responsibilities. PostgreSQL will also support advanced analytical queries, indexing, search, and performance monitoring.

The research will combine pharmaceutical domain questions with transferable data capabilities relevant to pharmaceutical, biotechnology, healthcare, technology, retail, e-commerce, and supply chain organizations.

The intended result is not simply a collection of charts. It is a traceable analytical system in which users can explore relationships between products, ingredients, formulations, therapeutic classifications, responsible firms, suppliers, inventory records, and drug labeling information.

## Core Objectives

- Develop a reliable pharmaceutical analytical data model.
- Transform source-level data into reusable analytical models using dbt.
- Orchestrate data workflows using Apache Airflow.
- Investigate product, ingredient, formulation, therapeutic class, firm, and labeling relationships.
- Examine FDA–DailyMed identifier coverage and source discrepancies.
- Build interactive analytical dashboards and record-level exploration.
- Demonstrate advanced PostgreSQL querying and performance optimization.
- Introduce automated transformation testing, SQL linting, documentation, and CI validation.
- Produce reproducible technical and research deliverables suitable for a professional portfolio.

---

# 2. Research Scope

The workstream is organized into eight interconnected research domains.

## 2.1 Pharmaceutical Product & Portfolio Intelligence

**Objective:** Analyze the structure and distribution of products represented in the available FDA NDC data.

Research questions:

1. How many distinct listed products, NDC identifiers, and package records are represented?
2. How do product-level and package-level records differ?
3. How are brand and generic product classifications distributed?
4. Which dosage forms and routes of administration are most frequently represented?
5. Which products contain multiple active ingredients?
6. Which products are associated with multiple NDC identifiers or packages?
7. How are product portfolios distributed across responsible firms?
8. Which products contain conflicting or incomplete information across available sources?

**Planned analytical outputs:**

- Product Portfolio Overview
- Product Classification Distribution
- Dosage Form and Route Analysis
- Product-to-Ingredient Relationship Analysis
- NDC and Package Structure
- Product 360° Analytical View

The analytical grain of every metric must be explicitly defined. Product records, NDC identifiers, packages, and ingredient relationships must not be counted as interchangeable entities.

## 2.2 Active Ingredient & Combination Product Intelligence

**Objective:** Investigate the composition and diversity of pharmaceutical products through their active ingredient relationships.

Research questions:

1. Which active ingredients appear in the largest number of distinct listed products?
2. What proportion of products contain one ingredient versus multiple ingredients?
3. Which ingredients are represented across the greatest number of dosage forms?
4. Which ingredients have multiple recorded strength presentations?
5. Which active ingredient combinations appear in multiple products?
6. Which ingredients are represented by different product names or responsible firms?
7. How do ingredient portfolios vary across product categories and therapeutic classifications?
8. Which ingredient records require normalization or source-level review?

**Planned analytical outputs:**

- Active Ingredient Portfolio
- Ingredient-to-Product Relationship Matrix
- Single-Ingredient vs Combination Product Analysis
- Ingredient Combination Analysis
- Ingredient Diversity by Dosage Form
- Ingredient and Responsible Firm Analysis

Ingredient relationships will be modeled independently from product, NDC, and package entities. Many-to-many relationships must be preserved without creating artificial duplicates during analytical joins.

## 2.3 Strength, Dosage Form & Route Intelligence

**Objective:** Examine pharmaceutical formulation characteristics while preserving their original measurement context.

Research questions:

1. Which strength presentations are most frequently represented?
2. Which ingredients have multiple strength presentations?
3. How do dosage forms vary for the same active ingredient?
4. How do routes of administration vary across products?
5. Which formulation combinations are associated with multiple responsible firms?
6. Which strength expressions can be reliably parsed into structured numerical components?
7. Which records require manual or rule-based normalization?
8. Which strength values must remain in their original textual form?

**Planned analytical outputs:**

- Strength Distribution Analysis
- Ingredient–Strength Comparison
- Dosage Form and Route Matrix
- Formulation Diversity Analysis
- Strength Parsing Exceptions
- Formulation 360° Exploration

The original strength expression must always be retained.

Values such as `500 mg`, `250 mg/5 mL`, `10 mg/mL`, and `0.05%` must not be treated as directly comparable numerical measurements without preserving their units, denominators, and measurement context.

## 2.4 Therapeutic Class Intelligence

**Objective:** Enrich pharmaceutical product and ingredient analysis with externally sourced drug classification information.

Potential enrichment source: NLM RxNorm and RxClass.

Research questions:

1. Which therapeutic or drug classification groups are represented in the available product portfolio?
2. How many distinct ingredients and products are associated with each classification?
3. Which ingredients are linked to multiple classification systems?
4. How do dosage forms and routes vary across classifications?
5. How do responsible firm portfolios differ across classification groups?
6. Which product-to-class relationships are exact, source-confirmed, candidate, or unresolved?
7. How do classification source and release versions affect analytical results?

**Planned outputs:**

- Therapeutic Class Portfolio
- Ingredient-to-Class Mapping
- Product-to-Class Mapping
- Classification Coverage
- Unresolved Classification Queue

External classifications must retain their source identifiers, classification systems, relationship types, and source version information.

A therapeutic class must never be assigned solely through an unverified product-name assumption. Uncertain mappings must remain identifiable as candidate or review records.

## 2.5 FDA–DailyMed Identifier & Label Intelligence

**Objective:** Investigate product identity, identifier relationships, label coverage, and discrepancies across FDA and DailyMed sources.

Research questions:

1. What proportion of FDA-listed product records can be linked to DailyMed label records?
2. Which identifiers support each relationship?
3. How many NDC identifiers are associated with each SPL set?
4. Can a single NDC be linked to multiple label records?
5. Which label records contain multiple product or NDC relationships?
6. How do title, ingredient, strength, and route fields differ between sources?
7. Which products remain unmatched?
8. What types of source discrepancies occur most frequently?
9. How do label versions change over time where historical versions are available?
10. Which records require additional source verification?

**Relationship classification:**

- Exact Match
- Source-Confirmed Relationship
- Candidate Match
- Unmatched
- Review Required

**Planned outputs:**

- FDA–DailyMed Coverage Analysis
- NDC–SPL Relationship Analysis
- Unmatched Identifier Register
- Multi-NDC / Multi-Label Analysis
- Source Discrepancy Report
- Label Metadata Explorer
- Label Version History

Every relationship must preserve its evidence and source provenance.

Fuzzy text similarity may identify candidate matches, but it must not automatically convert an uncertain relationship into a confirmed pharmaceutical association.

FDA NDC listing must not be interpreted as proof of FDA approval, clinical utilization, sales volume, or market share.

## 2.6 Responsible Firm & Portfolio Intelligence

**Objective:** Examine organizations responsible for listed product records and their associated product portfolios.

Research questions:

1. Which responsible firms have the largest number of listed products?
2. How many distinct ingredients are represented in each firm's portfolio?
3. Which firms have the greatest dosage form and route diversity?
4. How does FDA–DailyMed label coverage vary by firm?
5. Which firms have source-level naming inconsistencies?
6. Which firms share similar names and may require entity resolution?
7. Which product groups are represented by multiple responsible firms?

**Planned outputs:**

- Responsible Firm Portfolio
- Firm-to-Product Mapping
- Firm-to-Ingredient Mapping
- Firm Product Diversity
- Firm-Level Label Coverage
- Entity Resolution Review Queue

The FDA labeler or responsible firm field must not automatically be treated as the legal manufacturer, supplier, or commercial parent company. The source's actual definition must be retained.

## 2.7 Supplier, Inventory & Operational Intelligence

**Objective:** Explore available operational pharmacy data to demonstrate supplier and inventory analytics using the existing relational model.

Potential entities include suppliers, stock lots, products, sales, sale items, and inventory movements. Their actual table structures and available fields must be confirmed before analytical models are implemented.

Research questions:

1. How many products and stock lots are associated with each supplier?
2. How is current inventory distributed across suppliers?
3. Which suppliers account for the largest share of recorded inventory?
4. Which products have multiple suppliers?
5. Which stock lots are approaching their expiration dates?
6. Which products have high inventory concentration in a single supplier?
7. How do recorded inventory movements vary across products and suppliers?
8. Can historical sales records support product demand or inventory-turnover analysis?
9. Are order dates, expected delivery dates, and actual delivery dates available for supplier delivery performance analysis?

**Planned outputs:**

- Supplier Portfolio
- Supplier Scorecard
- Supplier-to-Product Relationships
- Inventory Distribution
- Near-Expiry Inventory Analysis
- Stock Movement Analysis
- Inventory Concentration Analysis

Supplier performance measures must only be calculated when the necessary operational data exists. On-time delivery, lead time, or fulfillment metrics must not be inferred from stock records alone.

## 2.8 Pharmaceutical Label Content Search

**Objective:** Develop a searchable analytical layer for DailyMed label content.

Potential capabilities:

- Search indexed label text.
- Search label metadata and product identifiers.
- Explore selected label sections.
- Identify labels containing specified terms.
- Compare label versions when source history is available.
- Navigate from a search result to the related product and SPL record.

PostgreSQL full-text search will be evaluated using `tsvector`, `tsquery`, and GIN indexes.

This capability is intended for document discovery and research navigation, not automated diagnosis, treatment recommendations, or clinical decision-making.
2.9 Pharmaceutical Data Source Readiness

The Pharmaceutical Intelligence Research workstream builds on the completed Data Source Integration & Expansion workstream.

The following source integrations are available for research, subject to their documented coverage boundaries.

Source

Existing integration

Research readiness considerations

FDA openFDA / NDC

Product, ingredient, and package records

Product and package grain must remain distinct.

DailyMed / SPL

303 prescription and OTC label records and associated relationships

The 47 documents outside the configured ETL scope must not be treated as integrated.

CMS NPPES

112,753 pharmacy organization records and 187,237 taxonomy relationships

Only the configured pharmacy organization subset is available in the current integration.

NLM RxNorm

Six PostgreSQL tables, including concepts, relationships, attributes, and NDC crosswalks

Direct source NDC assertions must not be interpreted as universal clinical equivalence.

NLM RxClass

22,667 classification records, 10 source-version records, and 327 sampled memberships

Membership coverage is limited to five sampled RxCUIs.

Research models must use the existing integrated tables as their starting point.

Additional extraction, API retrieval, or source expansion must be justified by a specific analytical requirement and approved before implementation.

Existing source records and validated integration outputs must not be unnecessarily recreated.

---

# 3. Technical Architecture

The planned architecture separates source ingestion, orchestration, analytical transformation, database storage, and user-facing reporting.

```text
EXTERNAL DATA SOURCES
    |
    |-- FDA NDC
    |-- DailyMed SPL
    |-- RxNorm / RxClass
    |-- Existing Pharmacy Operational Data
    |
    v
APACHE AIRFLOW — WORKFLOW ORCHESTRATION
    |
    |-- Schedule and Trigger
    |-- Task Dependencies
    |-- Retry and Failure Handling
    |-- Run Monitoring
    |
    v
PYTHON ETL & SOURCE INTEGRATION
    |
    |-- Extraction
    |-- Parsing
    |-- Standardization
    |-- Reconciliation
    |-- PostgreSQL Loading
    |
    v
POSTGRESQL
    |
    |-- Existing Source / Core Tables
    |-- Source Identifiers
    |-- Relationship Tables
    |
    v
SODA SOURCE QUALITY CHECKS
    |
    v
DBT ANALYTICS ENGINEERING
    |
    |-- Sources
    |-- Staging Models
    |-- Intermediate Models
    |-- Analytical Marts
    |-- Tests and Documentation
    |-- Model Lineage
    |
    v
DBT TESTS & ANALYTICAL VALIDATION
    |
    v
POSTGRESQL ANALYTICS LAYER
    |
    |-- Analytical Views
    |-- Materialized Views, where justified
    |-- Indexes
    |-- Full-Text Search
    |-- Similarity Search
    |
    +---------------------------+
    |                           |
    v                           v
METABASE                 TECHNICAL REPORTING
    |                           |
    |-- Overview                |-- Query Plans
    |-- Product Explorer        |-- Performance Results
    |-- Ingredient Explorer     |-- Model Documentation
    |-- Firm & Supply            |-- Research Findings
    |-- Label Intelligence      |-- Lineage and Tests
    |
    v
INTERACTIVE INTELLIGENCE PORTAL
```

Python remains responsible for source extraction, file parsing, and loading data into PostgreSQL. dbt operates after the data is available in PostgreSQL and manages SQL-based analytical transformations.

Apache Airflow coordinates the execution of these existing components. It does not replace Python ETL, dbt transformations, Soda validation, or PostgreSQL query execution.

The source and operational schemas must remain protected from unintended modifications by analytical transformation workflows.

---

# 4. Apache Airflow Workflow Orchestration

## 4.1 Purpose

Apache Airflow will orchestrate the data workflows required by the Pharmaceutical Intelligence platform.

Its responsibilities include:

- Scheduling workflows.
- Managing task dependencies.
- Triggering existing Python ETL processes.
- Coordinating PostgreSQL loading steps.
- Running Soda quality checks.
- Executing dbt transformations and tests.
- Managing retries and failures.
- Recording execution history and task logs.
- Providing operational visibility into pipeline runs.

Airflow will not replace the functionality of Python, PostgreSQL, dbt, or Soda.

The purpose is to make the platform's existing components operate as one controlled and reproducible workflow.

## 4.2 Proposed Main DAG

**DAG ID:** `pharmaceutical_intelligence_pipeline`

The initial implementation will use one clearly documented main DAG.

Proposed task sequence:

| Task ID | Responsibility | Technology |
|---|---|---|
| `check_run_configuration` | Validate run settings and required connections | Airflow |
| `extract_fda_data` | Execute approved FDA extraction workflow | Python |
| `extract_dailymed_data` | Execute approved DailyMed extraction workflow | Python |
| `extract_reference_data` | Retrieve approved classification reference data, when configured | Python |
| `transform_source_data` | Execute existing parsing and normalization logic | Python |
| `load_postgresql` | Load approved target tables | PostgreSQL / Python |
| `run_soda_checks` | Validate source data quality | Soda |
| `build_dbt_models` | Build analytical models and configured tests | dbt |
| `validate_analytical_models` | Verify model-level business rules | dbt |
| `publish_run_metadata` | Record execution status and source manifest | PostgreSQL |
| `prepare_reporting_outputs` | Confirm analytical marts are available | PostgreSQL |
| `refresh_power_bi` | Optional downstream refresh where configured | Power BI integration |

The FDA and DailyMed extraction tasks may run in parallel when their dependencies and resource limits permit.

The workflow must preserve the actual source-to-target dependencies.

## 4.3 Task Dependency Design

The intended execution sequence is:

```text
                   START
                     |
          CHECK RUN CONFIGURATION
                     |
           +---------+---------+
           |                   |
       EXTRACT FDA        EXTRACT DAILYMED
           |                   |
           +---------+---------+
                     |
            TRANSFORM SOURCE DATA
                     |
              LOAD POSTGRESQL
                     |
              SODA QUALITY CHECKS
                     |
                DBT BUILD
                     |
          ANALYTICAL MODEL VALIDATION
                     |
            PUBLISH RUN METADATA
                     |
           REPORTING AVAILABILITY
                     |
             OPTIONAL BI REFRESH
                     |
                    END
```

The actual DAG will be implemented using the existing ETL entry points after their interfaces and execution requirements have been inspected.

Existing Python functions and scripts should be reused wherever practical. Airflow must orchestrate the established ETL logic rather than introducing a separate, duplicated implementation of the same transformations.

## 4.4 Failure Handling and Data Quality Gates

**ETL reuse rule:** Airflow tasks must call the established, tested Python ETL entry points through thin orchestration wrappers. The DAG may pass run identifiers, configuration, parameters, and file paths, but it must not duplicate parsing, normalization, reconciliation, or loading logic. New transformation logic belongs in reusable Python or SQL modules and must have independent tests.

The orchestration workflow must distinguish between technical failures and data-quality exceptions.

**Technical failures:**

Examples include:

- Source API unavailable.
- Network timeout.
- PostgreSQL connection failure.
- ETL process failure.
- dbt model execution error.

Transient failures may use controlled retries and retry delays. Deterministic code or data-model errors should not be repeatedly retried without investigation.

**Data quality outcomes:**

- Critical `FAIL`: stop downstream publication.
- `REVIEW`: record the exception and apply the documented continuation policy.
- `PASS`: allow dependent tasks to continue.

A review result must not automatically be converted into a pass. The workflow must retain the original quality result and any approved exception status.

A failed source validation must not silently publish incomplete or unsupported analytical results.

## 4.5 Reliability and Reproducibility

Airflow workflows must follow these principles:

- Idempotent extraction and loading wherever practical.
- Explicit source snapshot and run metadata.
- Controlled retries for transient failures.
- Clear task-level logging.
- No credentials or secrets in DAG source code.
- Separate development and production-like execution targets.
- Explicit task dependencies.
- Configurable execution limits.
- Documented backfill behavior.
- No automatic historical backfill until source and database effects are understood.

Initial development will use manual triggering and controlled test runs. A recurring schedule will only be configured after the source update frequency and operational requirements have been verified.

The initial DAG should avoid unnecessary parallel execution or overlapping runs. Concurrency and catch-up policies must be configured deliberately.

## 4.6 Airflow Development and Configuration

Airflow development will use a compatible installation and provider configuration.

The exact Airflow version, executor, and provider versions must be selected after inspecting the current Python environment and Docker setup.

A local Docker Compose development environment may be used to demonstrate the scheduler, task execution, logs, and workflow monitoring.

Airflow's metadata database must be treated separately from the PharmacyOS analytical database. It should not be mixed with pharmaceutical business data or existing validated tables.

Database credentials, API keys, and other secrets must be stored in Airflow connections, environment variables, or an approved secrets backend, not hardcoded into DAG files.

The Airflow implementation must be small and functional before adding additional DAGs or deployment complexity.

## 4.7 Airflow Deliverables

- Main pharmaceutical intelligence DAG.
- Task dependency documentation.
- Reusable task or operator code where justified.
- Configuration and connection instructions.
- Execution logs and successful test-run evidence.
- Documented retry and failure policies.
- DAG validation tests.
- Airflow deployment instructions.
- Workflow monitoring screenshots.
- Pipeline execution summary.

A DAG file that merely imports successfully is not considered a completed orchestration implementation. The tasks must be executed and their dependencies and outcomes verified.

---

# 5. dbt Analytics Engineering Framework

dbt (data build tool) will be used to organize, execute, test, and document SQL transformations in PostgreSQL.

Python remains responsible for source extraction and loading. dbt begins after the relevant source data is available in PostgreSQL.

## 5.1 Project Structure

The proposed dbt project structure is:

```text
dbt/
|
|-- dbt_project.yml
|-- packages.yml
|
|-- models/
|   |
|   |-- staging/
|   |   |-- fda/
|   |   |-- dailymed/
|   |   |-- pharmacy/
|   |   |-- rxnorm/
|   |
|   |-- intermediate/
|   |   |-- product/
|   |   |-- ingredient/
|   |   |-- matching/
|   |   |-- formulation/
|   |   |-- firms/
|   |
|   |-- marts/
|       |-- product/
|       |-- ingredient/
|       |-- therapeutic_class/
|       |-- formulation/
|       |-- labels/
|       |-- firms/
|       |-- supply/
|
|-- snapshots/
|-- tests/
|-- macros/
|-- seeds/
|-- analyses/
|
|-- README.md
```

The actual source references and column definitions will be established after inspecting the existing PostgreSQL schema.

The proposed model names below describe intended analytical outputs. They do not assume that identically named source tables already exist.

## 5.2 Staging Layer

Naming convention: `stg_`

Purpose:

- Standardize source column names.
- Apply safe data type conversions.
- Preserve original source fields.
- Normalize identifiers where source specifications support it.
- Apply transparent basic cleaning.
- Document source-level grain.
- Retain source and load metadata where available.

Proposed models:

- `stg_fda_products`
- `stg_fda_packages`
- `stg_dailymed_labels`
- `stg_product_ingredients`
- `stg_suppliers`
- `stg_stock_lots`
- `stg_rxnorm_concepts`
- `stg_rxclass_relationships`

Only models supported by the inspected source schema will be implemented.

## 5.3 Intermediate Layer

Naming convention: `int_`

Purpose:

- Build reusable joins and relationship logic.
- Separate product, NDC, package, ingredient, and label grains.
- Prepare identifier matching evidence.
- Support responsible firm entity resolution.
- Prepare structured formulation attributes.
- Preserve ambiguous relationships for review.

Proposed models:

- `int_product_ingredient_mapping`
- `int_product_package_mapping`
- `int_fda_dailymed_matching`
- `int_product_strength_attributes`
- `int_ingredient_therapeutic_class`
- `int_firm_entity_candidates`
- `int_supplier_product_mapping`

## 5.4 Marts Layer

Naming convention: `mart_`

Purpose:

Create documented, tested analytical models for Metabase, SQL research, and downstream reporting.

Proposed models:

| Model | Purpose |
|---|---|
| `mart_product_360` | Consolidated analytical product view |
| `mart_ingredient_portfolio` | Ingredient-level product portfolio |
| `mart_therapeutic_class` | Drug classification analysis |
| `mart_formulation_strength` | Strength, dosage form, and route analysis |
| `mart_fda_dailymed_coverage` | Identifier and label coverage |
| `mart_labeler_portfolio` | Responsible firm portfolio analysis |
| `mart_supplier_inventory` | Supplier and inventory intelligence |
| `mart_source_exceptions` | Source discrepancies and review records |

## 5.5 dbt Testing and Documentation

**Generic tests**

- `unique`
- `not_null`
- `relationships`
- `accepted_values`

**Custom SQL tests**

- Product and identifier grain validation.
- Ingredient relationship integrity.
- Confirmed FDA–DailyMed relationship validation.
- Unexpected join multiplication checks.
- Analytical aggregation reconciliation.
- Business-rule validation for selected mart models.

**Documentation**

- Model descriptions.
- Column descriptions.
- Source descriptions.
- Data grain definitions.
- Model dependencies.
- Business definitions for analytical measures.

**Lineage**

- Generate the dbt dependency graph.
- Document source-to-model relationships.
- Connect analytical models to relevant Metabase dashboards through dbt exposures where appropriate.

**Snapshots**

- Evaluate dbt snapshots only for entities with reliable unique identifiers and appropriate change-tracking fields.
- Historical tracking begins when snapshots are implemented; it must not be presented as complete historical coverage for earlier periods.

---

## 5.6 Operational Analytics Readiness

The operational relations `suppliers`, `stock_lots`, `inventory_movements`, `sales`, and `sale_items` were empty in the recorded December 16, 2026 baseline. Their operational marts must remain blocked until a reviewed dataset is available.

The project will use clearly identified synthetic demonstration records to exercise inventory, supplier, sales-line, and stock-movement analytics. These records are not real pharmacy transactions and must not be used to claim actual sales, demand, consumption, supplier performance, or market activity.

Operational transformations must be built only after the physical columns, defaults, check constraints, foreign keys, and business rules have been inspected. The seed process must be deterministic, transactional, repeatable, and auditable. It must not truncate or overwrite existing source records.

# 6. PostgreSQL Advanced Analytics & Performance Engineering

PostgreSQL will be used as more than a data storage layer. This workstream will demonstrate advanced SQL, analytical database design, indexing, search, execution-plan interpretation, and workload monitoring.

## 6.1 Query Performance Lab

Four representative analytical queries will be benchmarked.

| Query ID | Scenario | Primary focus |
|---|---|---|
| QP-01 | Product–Ingredient–Package analysis | Join cardinality and aggregation |
| QP-02 | FDA–DailyMed identifier matching | Join strategy and index utilization |
| QP-03 | Ingredient–Therapeutic Class–Formulation analysis | CTEs, window functions and aggregation |
| QP-04 | DailyMed label content search | Full-text search and GIN indexing |

Each benchmark will include:

1. Baseline SQL query.
2. Baseline execution plan.
3. Execution-plan interpretation.
4. Identified performance issue or optimization opportunity.
5. Proposed optimization.
6. Optimized execution plan.
7. Before-and-after comparison.
8. Technical interpretation and limitations.

## 6.2 Execution Plan Analysis

The primary tool will be:

```sql
EXPLAIN (
    ANALYZE,
    BUFFERS,
    VERBOSE,
    SETTINGS,
    FORMAT JSON
)
SELECT ...;
```

The following metrics will be recorded where applicable:

- Planning Time.
- Execution Time.
- Estimated Rows.
- Actual Rows.
- Shared Buffer Hits.
- Shared Buffer Reads.
- Temporary Reads and Writes.
- Scan Methods.
- Join Methods.
- Sort and Aggregation Operations.
- Index Utilization.

Execution plans will be retained in machine-readable JSON and a human-readable format for technical reporting.

Performance comparisons must use the same dataset and comparable database conditions. Repeated measurements will be collected, with median execution time reported where practical.

`EXPLAIN ANALYZE` executes the statement. Mutating SQL statements must not be run as ordinary performance experiments against protected source data.

## 6.3 PostgreSQL Capabilities to Evaluate

### A. pg_stat_statements

Purpose:

- Monitor query execution workloads.
- Identify frequently executed SQL statements.
- Examine total and average execution time.
- Identify high-resource query patterns.

The extension will be enabled only when permitted by the database configuration and administrative privileges.

### B. pg_trgm

Purpose:

- Identify candidate similarities between firm names.
- Identify possible product-name variations.
- Support entity-resolution review workflows.
- Evaluate GIN or GiST trigram indexes.

Similarity scores are candidate-generation evidence, not automatic entity confirmation.

### C. Full-Text Search

Purpose:

- Search DailyMed label content.
- Support keyword-driven label exploration.
- Evaluate `tsvector`, `tsquery`, and GIN indexes.
- Link matching label content to source product records.

### D. Views and Materialized Views

Purpose:

- Create reusable analytical query interfaces.
- Precompute expensive aggregations where justified.
- Reduce repeated execution of complex reporting queries.

Materialized views will only be introduced when refresh requirements and benchmark results support them.

### E. Index Strategy

Index types to evaluate:

- B-tree indexes for identifiers, equality filters, and joins.
- Composite B-tree indexes for frequently combined predicates.
- GIN indexes for full-text search and selected JSONB operations.
- GIN/GiST trigram indexes for text similarity searches.

Index changes must be supported by measurements. An index is not considered an optimization success unless its effects on query performance and storage/write costs are evaluated.

### F. Database Statistics

The research will examine:

- `ANALYZE` statistics.
- Table and index sizes.
- Sequential and index scan statistics.
- Cardinality-estimation differences.
- Index usage and maintenance considerations.

Partitioning and advanced planner statistics will be considered only where the dataset scale, data distribution, and query patterns justify them.

---

# 7. Reporting and Analytical Interfaces

The reporting tools have separate responsibilities. They must not be presented as interchangeable products or as live-connected systems unless the corresponding connection and refresh behavior have been implemented and tested.

## 7.1 Power BI — Executive and Quality Reporting

Power BI is the primary executive and portfolio reporting deliverable.

Its responsibilities include:
- Advanced Data Quality scorecard and reconciliation findings.
- Executive-level pharmaceutical data coverage and quality indicators.
- Curated product, source, and model-level reporting pages.
- KPI definitions, semantic relationships, and documented measure logic.
- A native `.pbix` report with versioned release evidence.

The existing PharmacyOS Power BI V3 report has been visually reviewed. Any future change must be validated against the PostgreSQL baseline and the relevant source-quality evidence. Do not claim automatic refresh or a live database connection unless it has been configured and tested.

## 7.2 HTML Dashboard — Portable Snapshot and Technical Preview

The standalone HTML dashboard is a portable, browser-based presentation of a curated project snapshot.

Its responsibilities include:
- Showing the recorded database footprint and source inventory.
- Presenting the captured data-quality outcomes and selected reconciliation findings.
- Providing a self-contained portfolio preview that does not require Power BI.
- Displaying the snapshot date, evidence date, scope limitations, and methodology notes.

The HTML dashboard is a snapshot unless a live API or database connection is separately implemented and verified. It must not be described as automatically refreshed.

## 7.3 Metabase — Optional Interactive SQL Exploration

Metabase is reserved for a future analyst-facing exploration interface. Its intended role is interactive filtering, saved SQL questions, and navigation across approved analytical marts.

Metabase is not the executive scorecard and does not replace the Power BI report or standalone HTML snapshot. It must not be reported as deployed or completed unless a working deployment, read-only PostgreSQL connection, approved analytical permissions, dashboard assets, and runtime validation evidence exist.

Metabase remains a later implementation option. It is not a prerequisite for the current Power BI and HTML release deliverables.

## 7.4 Reporting Responsibility Matrix

| Tool | Primary responsibility | Data access and freshness | Release status |
|---|---|---|---|
| Power BI | Executive reporting, quality scorecard, curated portfolio analytics | Validated model or curated snapshot; refresh behavior must be documented | V3 report exists and has been visually reviewed |
| HTML dashboard | Portable project and quality snapshot | Exported snapshot with visible snapshot and evidence dates | HTML preview exists; no live-refresh claim |
| Metabase | Future interactive SQL exploration over approved marts | Dedicated read-only account and approved analytical schemas | Planned option; do not claim deployment without runtime evidence |

All reporting outputs must distinguish observed source facts, validated relationships, candidate matches, sampled coverage, synthetic demonstration records, and unresolved limitations.

# 8. Data Quality, Governance & Analytical Controls

The research models must preserve the data-quality principles established in the preceding workstream.

Required controls:

- Source provenance.
- Identifier preservation.
- Explicit data grain.
- Primary and foreign key integrity.
- Nullability and uniqueness checks.
- Relationship cardinality checks.
- Duplicate amplification detection.
- Source reconciliation.
- Candidate-match review.
- Version and timestamp tracking where available.

Every important analytical metric must have:

1. Metric name.
2. Business definition.
3. SQL calculation logic.
4. Source model.
5. Grain.
6. Inclusion and exclusion criteria.
7. Known limitations.

## Relationship Evidence

The following evidence categories must remain distinct:

- Exact Match
- Source-Confirmed Relationship
- Candidate Match
- Unmatched
- Review Required

No unsupported relationship may be created merely to improve a coverage percentage.

## Terminology and Interpretation

The following distinctions must remain explicit:

- Product is not the same as NDC.
- NDC is not the same as package.
- Ingredient is not the same as product.
- FDA labeler is not necessarily the legal manufacturer.
- Responsible firm is not the same as pharmacy supplier.
- Listed product count is not sales volume.
- Listed product count is not market share.
- NDC listing does not establish FDA approval.
- Recorded inventory is not automatically equivalent to demand or consumption.
## 8.1 Source Coverage and Evidence Classification
All analytical relationships must retain their evidence category and source provenance.

The following categories must remain distinguishable:

Evidence category

Meaning

Direct Source Assertion

An association explicitly provided by an authoritative source.

Source-Confirmed Relationship

A relationship supported by an identifiable source record or relationship definition.

Exact Identifier Match

A matching identifier under a documented normalization rule.

Candidate Match

A potential relationship identified through heuristic or similarity-based analysis.

Unmatched

No supported relationship was identified.

Review Required

Available evidence is insufficient or conflicting and requires investigation.

An exact identifier match does not automatically establish clinical equivalence.

A source-provided NDC association must retain its original evidence and source context.

RxClass query RxCUI values and returned member RxCUI values must remain separate. Related concepts returned by an API must not be silently treated as identical to the queried concept.

Classification coverage must be calculated using the actual membership records available in PostgreSQL, not the size of the class catalogue alone.

Candidate matches must never be included in confirmed relationship metrics unless independently validated.

---

## 8.2 Synthetic Operational Data and Inventory Demonstration

The five operational tables are not populated by FDA, DailyMed, NPPES, RxNorm, or RxClass. Those sources provide pharmaceutical reference or provider information; they do not provide this project's pharmacy-specific supplier orders, inventory receipts, sales transactions, or stock movements.

To enable controlled engineering demonstrations, the operational tables may be populated with synthetic records after their actual schema and constraints have been inspected.

The synthetic dataset must follow these rules:
- Supplier names and supplier identifiers must be clearly fictional and must not imply real supplier relationships.
- Stock lots must reference valid existing product records and valid synthetic supplier records.
- Sales and sale items must use internally consistent transaction dates, quantities, and unit prices.
- Inventory movements must reconcile to the related stock lots and, where applicable, sale transactions.
- No real patient, customer, prescription, or confidential pharmacy transaction data may be used.
- Synthetic records must be identifiable through existing source/status fields where available and through a versioned seed manifest.
- No new columns or constraints may be added to the existing `public` schema as part of seeding without a separate reviewed migration.
- Seed execution must verify the target database identity, run in a transaction, preserve existing rows, and abort if the target is not the designated development/demo target.
- A repeated seed run must not create duplicate synthetic records.

If the existing schema has no reliable way to distinguish synthetic rows from real operational rows, the synthetic dataset must be loaded into an isolated demonstration database rather than mixed into canonical operational records.

The resulting analysis must be labelled **Synthetic Demonstration Data**. It may demonstrate joins, stock-balance logic, and analytical workflows, but it cannot support claims about real-world pharmacy demand, sales, consumption, supplier performance, or inventory turnover.

## 8.3 Data Quality Framework Ownership

The validation tools have distinct responsibilities:

| Control layer | Owner | Responsibility |
|---|---|---|
| Physical relational integrity | PostgreSQL | Primary keys, foreign keys, unique constraints, check constraints, and approved database invariants |
| Source contracts and source monitoring | Soda | Existing source-level contracts and monitoring; preserve established Soda checks |
| Expectation-based batch validation | Great Expectations | Batch volume, distribution drift, cross-source expectations, and approved acceptance policies |
| Transformed analytical model validation | dbt tests | Model grain, uniqueness, required fields, relationships, accepted values, and model-specific SQL invariants |
| Python logic validation | pytest | Parsing, extraction helpers, deterministic transformations, matching logic, and orchestration helpers |
| Workflow coordination | Airflow | Dependencies, retries, execution status, run metadata, logs, and failure propagation; Airflow does not replace validation tools |

Great Expectations is a required part of the target quality framework, not an optional enhancement. Avoid duplicating the same assertion across tools unless the separate execution boundary provides a documented reason.

# 9. Development Quality and Automation

The following engineering practices will be evaluated and introduced where appropriate.

## SQLFluff

Purpose:

- SQL style consistency.
- SQL linting.
- Consistent model formatting.
- dbt SQL quality checks.

## GitHub Actions

Purpose:

- Automated SQL linting.
- dbt project parsing and compilation.
- dbt model tests.
- Airflow DAG validation.
- Build validation in a dedicated development/test environment.

## Docker Compose

Purpose:

- Reproducible local PostgreSQL, Metabase, and Airflow development environments.
- Standardized setup instructions.
- Easier project handover and demonstration.

Docker must not be used to overwrite or replace the existing project database without an explicit, tested migration plan.

## Soda

Existing Soda quality contracts remain part of the upstream data-quality framework.

Soda and dbt tests serve complementary functions:

- Soda validates selected source and data-quality expectations.
- dbt tests validate transformation logic and analytical-model integrity.

Airflow orchestrates their execution and records task outcomes; it does not replace either quality framework.

## pytest

Purpose:

- Test Python extraction and transformation functions.
- Verify ETL behavior.
- Test data parsing and normalization logic.
- Validate Airflow helper functions independently of full DAG execution.

## Optional Orchestration Enhancements

The initial Airflow implementation will focus on one functioning, documented DAG.

Additional DAGs, complex deployment architectures, and advanced orchestration patterns will only be added when operational needs justify them.

The initial implementation should prioritize reliability, clear task dependencies, safe retries, idempotency, execution logs, and reproducibility.

---

# 10. Proposed Repository Structure

The following structure is the target organization for this workstream. Existing repository conventions and files must be inspected before creating or moving project assets.

```text
pharmacy-management-system/
|
|-- data/
|   |-- raw/
|   |-- processed/
|   |-- README.md
|
|-- etl/
|   |-- extract/
|   |-- transform/
|   |-- load/
|
|-- database/
|   |-- schema/
|   |-- indexes/
|   |-- er_diagram/
|
|-- dbt/
|   |-- dbt_project.yml
|   |-- packages.yml
|   |-- models/
|   |   |-- staging/
|   |   |-- intermediate/
|   |   |-- marts/
|   |-- tests/
|   |-- macros/
|   |-- snapshots/
|   |-- seeds/
|   |-- analyses/
|   |-- README.md
|
|-- data_quality/
|   |-- soda/
|       |-- checks/
|
|-- orchestration/
|   |-- airflow/
|       |-- dags/
|       |   |-- pharmaceutical_intelligence_pipeline.py
|       |-- config/
|       |-- tests/
|       |-- README.md
|
|-- performance/
|   |-- queries/
|   |-- baseline_plans/
|   |-- optimized_plans/
|   |-- benchmarks/
|   |-- screenshots/
|   |-- PERFORMANCE_REPORT.md
|
|-- bi/
|   |-- metabase/
|   |   |-- dashboard_design/
|   |   |-- saved_questions/
|   |   |-- exports/
|   |-- power_bi/
|       |-- dashboards/
|       |-- screenshots/
|
|-- research/
|   |-- pharmaceutical_intelligence/
|       |-- README.md
|       |-- notebooks/
|       |-- reports/
|       |-- visualizations/
|       |-- findings/
|
|-- tests/
|   |-- unit/
|   |-- integration/
|
|-- docs/
|   |-- architecture/
|   |-- data_dictionary/
|   |-- data_lineage/
|   |-- source_mapping/
|   |-- metric_definitions/
|   |-- technical_decisions/
|
|-- .github/
|   |-- workflows/
|
|-- docker-compose.yml
|-- .env.example
|-- .gitignore
|-- README.md
```

Not all directories need to be created immediately. Each directory should be added when its corresponding workstream begins and its purpose is confirmed.

Large raw datasets, private database credentials, API secrets, local Airflow logs, generated temporary files, and sensitive configuration must not be committed to Git.

The top-level repository must be inspected before placing shared ETL, database, and quality components. The Pharmaceutical Intelligence README remains the authoritative scope document for this workstream.

---

# 11. Reproducibility and Configuration

The dbt project will use a dedicated PostgreSQL development target and a separate analytics development schema.

Credentials must not be stored in version-controlled files.

For local dbt Core development, the PostgreSQL adapter will be installed using a compatible environment configuration:

```bash
python -m pip install dbt-postgres
```

The dbt profile should be stored outside the project repository, normally under:

```text
%USERPROFILE%\.dbt\profiles.yml
```

The connection will use environment variables for sensitive settings.

Airflow will use separately configured connections and environment-based secrets. Its metadata database must remain separate from the PharmacyOS business and analytics data.

The Airflow development environment will use a compatible Airflow release and provider configuration. Installation instructions must follow the official version-specific constraints and deployment documentation.

A development target must be configured before building analytical models. Source schemas must remain protected, and generated models must be written only to explicitly approved development or analytics schemas.

Dependencies and compatible versions will be documented after inspecting the existing Python environment.

---

# 12. Proposed Deliverables

| ID | Deliverable | Expected evidence |
|---|---|---|
| PI-01 | Research Readiness & Schema Inventory | Schema inventory and source map |
| PI-02 | dbt Analytics Engineering Project | Models, sources, tests, documentation and DAG |
| PI-03 | Product Intelligence | Product Portfolio and Product 360° |
| PI-04 | Ingredient Intelligence | Ingredient and combination analysis |
| PI-05 | Therapeutic Class Intelligence | Source-backed classification mappings |
| PI-06 | Formulation Intelligence | Strength, dosage form and route analysis |
| PI-07 | FDA–DailyMed Intelligence | Coverage and relationship analysis |
| PI-08 | Responsible Firm Intelligence | Firm portfolios and entity review |
| PI-09 | Supplier & Inventory Intelligence | Supplier and inventory analysis |
| PI-10 | PostgreSQL Performance Lab | Four benchmarked query scenarios |
| PI-11 | PostgreSQL Search Capabilities | Full-text and similarity search |
| PI-12 | Metabase Intelligence Portal | Five linked dashboard areas |
| PI-13 | Apache Airflow Orchestration | Functional DAG, logs, dependency and failure evidence |
| PI-14 | Data Dictionary & Lineage | Definitions, sources and dependency graph |
| PI-15 | Automated Technical Validation | Soda, dbt, SQLFluff, pytest and CI results |
| PI-16 | Research Findings Report | Evidence-based analytical conclusions |

Final release will include SQL scripts, model documentation, benchmark results, workflow execution evidence, dashboard screenshots or exports, and a consolidated research report.

---

# 13. Research Acceptance Criteria

The Pharmaceutical Intelligence Research workstream will be considered complete only when:

- Source tables and their grains have been inventoried.
- The analytical data model is documented.
- dbt models build successfully in the intended development environment.
- Generic and custom dbt tests pass or have documented, accepted exceptions.
- Data lineage and model documentation are generated.
- Research questions have reproducible SQL logic.
- Product, ingredient, formulation, firm, and label relationships are validated.
- FDA–DailyMed coverage and exceptions are documented.
- Therapeutic class enrichment preserves source provenance and mapping evidence.
- PostgreSQL performance experiments include baseline and optimized evidence.
- Search and indexing capabilities are tested against relevant workloads.
- The Metabase portal contains its planned analytical sections.
- Dashboard metrics have documented definitions and limitations.
- Airflow DAGs execute successfully in the development environment.
- Airflow task dependencies, logs, retry behavior, and failure handling have been tested.
- The orchestration workflow can coordinate the approved ETL, Soda, and dbt processes.
- Supplier and inventory metrics are restricted to available, verified fields.
- A final research findings report is produced.
- The workstream's technical artifacts are organized and reproducible.

A technology is not considered implemented merely because it appears in this README. Each capability must be supported by a working artifact, test result, or documented technical experiment.

---

# 14. Research Governance and Phase Control

**Current status: IMPLEMENTATION IN PROGRESS — CONTROLLED DEVELOPMENT**

The Advanced Data Quality phase has been formally closed with the accepted status `PASS_WITH_LIMITATIONS`. The project owner has approved the transition to Pharmaceutical Intelligence Research. The workstream is therefore no longer classified as `PLANNED — NOT STARTED`.

The transition approval does not mean that every planned technology, model, or dashboard has been completed. Implementation status must be reported against actual artifacts and execution evidence.

## Verified project state

- The December 16, 2026 read-only PostgreSQL baseline recorded 21 public tables, 223 columns, 232 constraints, and 58 indexes.
- The dbt project has 21 source definitions and 21 staging models. The current recorded offline parse includes 161 tests and passed. A successful parse does not prove that models have been built or tested against PostgreSQL.
- Core models and analytical marts must not be described as complete unless their SQL has been implemented, executed in the approved target, and validated.
- Great Expectations is a required validation component. Existing Soda source contracts remain in place; dbt tests and pytest retain their separate responsibilities.
- The Airflow DAG source and static structural tests exist. Static tests do not prove a successful Airflow deployment or a successful runtime DagRun. Runtime execution, logs, dependency behavior, retries, and failure handling still require evidence.
- The native Power BI V3 report exists and has been visually reviewed.
- The standalone HTML dashboard exists as a curated snapshot. It must not be described as a live or automatically refreshed dashboard.
- The five operational tables were empty in the December 16, 2026 baseline. Synthetic operational data preparation is in scope, but the records must be explicitly labelled as synthetic and loaded only after schema and constraint inspection.
- The RxClass relationship evidence remains a stratified sample. It must not be described as complete RxCUI coverage.
- The existing source tables and source ETL logic remain protected. Analytical work must not silently change source records or source semantics.

## Implementation controls

1. Reuse established Python ETL functions and scripts. Airflow must orchestrate these entry points rather than implement duplicate transformation logic.
2. Keep existing source tables read-only for analytical transformations.
3. Apply database changes only through reviewed, reproducible, reversible migrations and only in an explicitly approved target.
4. Build dbt core models and marts only after grain, identity, provenance, KPI, and consumer requirements are documented.
5. Retain original `PASS`, `REVIEW`, and `FAIL` outcomes. A `REVIEW` result must never be silently converted into a pass.
6. Do not publish downstream outputs after a critical validation failure.
7. Record synthetic demonstration data separately from observed public-source data and real operational records.
8. Do not claim a capability is complete because a configuration file, DAG, model definition, or dashboard design exists. Completion requires execution evidence.

The current phase is **authorized and in controlled implementation**. Individual releases and production-like runs remain subject to their specific technical preflight, validation, and approval gates.

# 15. Research Phase Entry Checklist

## 15.1 Phase Authorization

- Advanced Data Quality is closed with the accepted status `PASS_WITH_LIMITATIONS`.
- The transition to Pharmaceutical Intelligence Research has been explicitly approved.
- The current workstream status is `IMPLEMENTATION IN PROGRESS — CONTROLLED DEVELOPMENT`.
- Completed, in-progress, blocked, sampled, and planned deliverables are reported separately.

## 15.2 Source and Database Readiness

- Confirm the current database identity before every write-capable operation.
- Use a read-only inventory to inspect schemas, tables, columns, types, defaults, primary keys, foreign keys, unique constraints, check constraints, and indexes.
- Preserve source identifiers, row grain, provenance, and the original source values.
- Verify the current row counts of `suppliers`, `stock_lots`, `inventory_movements`, `sales`, and `sale_items`.
- Do not infer supplier, stock, or sales activity from pharmaceutical reference datasets.

## 15.3 Synthetic Operational Data Readiness

- Inspect the exact operational table definitions before generating insert statements.
- Define a deterministic synthetic seed version and a run manifest.
- Use fictional supplier records and synthetic transaction references.
- Validate product, supplier, lot, sale, sale-item, and movement foreign-key relationships.
- Reconcile opening stock, receipts, sale deductions, adjustments, and ending stock.
- Use a transaction and abort on any constraint failure.
- Never truncate or delete existing records as part of the seed process.
- Use an isolated demonstration database if the current schema cannot reliably distinguish synthetic records from real operational records.

## 15.4 Engineering and Quality Gates

- Reuse the established Python ETL entry points from Airflow.
- Preserve Soda source contracts.
- Execute Great Expectations batch expectations.
- Run dbt tests against the approved development target.
- Run pytest for Python transformation and orchestration helper logic.
- Verify that `FAIL` stops downstream publication and that `REVIEW` remains visible.
- Validate Airflow runtime behavior separately from static DAG tests.
- Build analytical marts only after the required inputs, grain, business definitions, and quality gates are verified.

## 15.5 Reporting and Release Gates

- Validate Power BI measures against approved SQL or dbt outputs.
- Label the HTML dashboard with the exact snapshot and evidence dates.
- Keep Metabase classified as planned until a working, permission-controlled deployment is verified.
- Include synthetic-data scope notes in every report that uses synthetic operational records.
- Publish no live-refresh, full-coverage, or production-readiness claim without supporting evidence.

# 16. Technical References

## dbt

- [dbt Developer Hub](https://docs.getdbt.com/)
- [Connect dbt Core to PostgreSQL](https://docs.getdbt.com/docs/local/connect-data-platform/postgres-setup)
- [dbt Build Command](https://docs.getdbt.com/reference/commands/build)
- [dbt Documentation and Lineage](https://docs.getdbt.com/docs/build/view-documentation)

## Apache Airflow

- [Apache Airflow Official Website](https://airflow.apache.org/)
- [Apache Airflow Documentation](https://airflow.apache.org/docs/)
- [DAGs and Workflow Authoring](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html)
- [TaskFlow API](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html)
- [Airflow Best Practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html)
- [Airflow Docker Deployment](https://airflow.apache.org/docs/apache-airflow/stable/howto/docker-compose/index.html)

## PostgreSQL

- [EXPLAIN and Execution Plans](https://www.postgresql.org/docs/current/using-explain.html)
- [EXPLAIN SQL Reference](https://www.postgresql.org/docs/current/sql-explain.html)
- [pg_stat_statements](https://www.postgresql.org/docs/current/pgstatstatements.html)
- [pg_trgm](https://www.postgresql.org/docs/current/pgtrgm.html)
- [Full-Text Search](https://www.postgresql.org/docs/current/textsearch.html)
- [ANALYZE](https://www.postgresql.org/docs/current/sql-analyze.html)

## Metabase

- [PostgreSQL Database Connection](https://www.metabase.com/docs/latest/databases/connections/postgresql)
- [Dashboard Filters](https://www.metabase.com/docs/latest/dashboards/filters)
- [Dashboard Interactivity](https://www.metabase.com/docs/latest/dashboards/interactive)

## Pharmaceutical Data Sources

- [FDA National Drug Code Directory](https://www.fda.gov/drugs/drug-approvals-and-databases/national-drug-code-directory)
- [DailyMed Web Services](https://dailymed.nlm.nih.gov/dailymed/app-support-web-services.cfm)
- [NLM RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/)
- [NLM RxClass API](https://lhncbc.nlm.nih.gov/RxNav/APIs/RxClassAPIs.html)

## Development and Testing

- [SQLFluff Documentation](https://docs.sqlfluff.com/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [pytest Documentation](https://docs.pytest.org/)

---

**PharmacyOS — Pharmaceutical Intelligence Research**

*Evidence-based pharmaceutical analytics, analytics engineering, workflow orchestration, and PostgreSQL performance research.*
