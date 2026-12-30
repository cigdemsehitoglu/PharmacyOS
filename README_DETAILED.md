# PharmacyOS
## Pharmaceutical Data Engineering & Intelligence Platform

**Portfolio Project | Pharmaceutical Data Engineering · Analytics Engineering · PostgreSQL · Data Quality · Business Intelligence**

**Project Status (verified 30 December 2026):** Five-source data integration established · Advanced Data Quality `PASS_WITH_LIMITATIONS` · dbt parsing passed; database-connected model execution pending · Airflow DAG structural tests 6/6 PASS; runtime deployment and end-to-end execution pending · Synthetic operational demonstration data loaded · Native Power BI report created, validated and opened

---

# 1. Project Overview

PharmacyOS is a modular pharmaceutical data engineering and intelligence platform designed to integrate, standardize, validate, and analyze publicly available pharmaceutical and healthcare datasets.

The project combines pharmaceutical domain knowledge with practical data engineering, relational database development, analytics engineering, data quality management, SQL performance optimization, and business intelligence.

The current implementation integrates five public pharmaceutical and healthcare data sources:

- **FDA openFDA — National Drug Code Directory:** Pharmaceutical product listing, ingredient, package, and identifier information.
- **DailyMed — National Library of Medicine:** Structured pharmaceutical drug labeling and product relationship information.
- **CMS NPPES — National Plan and Provider Enumeration System:** Healthcare provider and organization registry information, including pharmacy-related taxonomy classifications.
- **NLM RxNorm:** Standardized clinical drug concepts, terminology relationships, attributes, and NDC crosswalk information.
- **NLM RxClass:** Drug classification catalogue, source-version information, and sampled drug-to-class membership relationships.

The platform uses Python-based source-specific extraction and transformation workflows and PostgreSQL as its central relational data environment.

The implementation also includes SQL analysis, Python exploratory data analysis, database integrity validation, source reconciliation, and documented data provenance.

The platform has progressed beyond source integration and exploratory analytics into pharmaceutical data modeling, data warehouse implementation, analytics engineering, data quality orchestration, and business intelligence.

The implementation includes a structured dbt project (parsing passed; database-connected model execution pending), an Airflow DAG (structural tests 6/6 PASS; runtime deployment and end-to-end execution pending), Great Expectations validation components, database migrations, and synthetic operational demonstration data.

The remaining development priorities focus on final technical verification, evidence-based documentation, performance evaluation, and portfolio release preparation.

## Project Identity

**PharmacyOS — Pharmaceutical Data Engineering & Intelligence Platform**

The project is intended to demonstrate practical capabilities relevant to:

- Data Engineering
- Analytics Engineering
- Pharmaceutical Data Analysis
- Healthcare Data Analytics
- SQL and Relational Database Development
- Data Quality Engineering
- Database Performance Optimization
- Business Intelligence
- Data Integration and Entity Resolution
- Data Modeling and Data Governance

**Scope clarification:** PharmacyOS is a pharmaceutical data infrastructure and analytical intelligence project. It is not a production pharmacy dispensing system, prescription processing application, clinical decision-support system, or operational pharmacy management product.

---

# 2. Project Status at a Glance

The project is organized into six main workstreams.

| Workstream | Scope | Current Status |
|---|---|---|
| 01. Data Engineering & Integration | FDA, DailyMed, NPPES, RxNorm, RxClass and PostgreSQL integration | Five-source integration established and independently verified |
| 02. Database Validation | Primary keys, foreign keys, duplicates, orphan checks and business rules | Principal checks developed; NPPES reconciliation verified |
| 03. Exploratory Data Analysis | Ten analytical modules, reports, tables and figures | Developed; systematic verification and sign-off remain |
| 04. Advanced Data Quality | Source reconciliation, quality dimensions, Soda, scorecards and dashboards | Assessment established; release finalization in progress |
| 05. Pharmaceutical Intelligence Engineering | Data warehouse, dbt models, advanced SQL, pharmaceutical intelligence and workflow orchestration | Implementation in progress; dbt parsing passed, model execution pending, and Airflow runtime deployment pending |
| | 06. Final Portfolio Release | Power BI PBIX, final reports, tests, documentation and repository release | **COMPLETED — Portfolio deliverables assembled, validated and published** |

# 2. Project Status at a Glance

The project is organized into six main workstreams.

| Workstream | Scope | Current Status |
|---|---|---|
| 01. Data Engineering & Integration | FDA, DailyMed, NPPES, RxNorm, RxClass and PostgreSQL integration | Five-source integration established and verified |
| 02. Database Validation | Primary keys, foreign keys, duplicates, orphan checks and business rules | Principal checks developed; NPPES reconciliation verified |
| 03. Exploratory Data Analysis | Ten analytical modules, reports, tables and figures | Analytical modules and deliverables developed |
| 04. Advanced Data Quality | Source reconciliation, quality dimensions, Soda, Great Expectations, scorecards and dashboards | `PASS_WITH_LIMITATIONS`; assessment findings documented |
| 05. Pharmaceutical Intelligence Engineering | Data warehouse design, dbt models, migrations, quality validation and Airflow orchestration | Implementation progressed; dbt parsing passed, model execution pending, and Airflow runtime deployment pending |
| 06. Final Portfolio Release | Native Power BI report, technical documentation, tests and repository release | Portfolio deliverables assembled; final verification and documentation consistency remain |

## 2.1 Current Verified Position

The project has progressed through five-source integration, Advanced Data Quality assessment, data warehouse implementation, analytics engineering, workflow orchestration, and business intelligence.

- Five public data sources have been integrated into PostgreSQL.
- The expanded relational database contains 21 tables.
- Six RxNorm tables have been created, loaded, and independently verified.
- Three RxClass tables have been created, loaded, and independently verified.
- RxNorm–FDA NDC crosswalk validation has passed within its documented scope.
- RxClass membership integration has passed its controlled five-RxCUI sample validation.
- The five-source register and source documentation have been updated.
- Ten EDA modules and their analytical deliverables have been developed.
- NPPES taxonomy primary-flag reconciliation has been corrected and validated.
- The Advanced Data Quality assessment has an overall result of `PASS_WITH_LIMITATIONS`.
- The recorded Advanced Data Quality findings register contains 12 PASS, 3 REVIEW, and 0 FAIL findings.
- Seven Soda contracts have passed.
- Great Expectations source and PostgreSQL batch validation checkpoints have been executed.
- The final Excel Quality Scorecard has been generated and verified.
- The native Power BI V3 report has been created, structurally validated, opened, and visually reviewed in Power BI Desktop.
- The Power BI report contains five report pages and 37 visual definitions.
- The data warehouse implementation structure has been established.
- The dbt project parses successfully; database-connected model execution remains pending.
- The Airflow DAG passes 6/6 structural tests; runtime deployment and end-to-end execution remain pending.
- The implemented orchestration architecture includes Soda, Great Expectations, and dbt workflow components.
- Five operational tables have been populated with synthetic demonstration data.

Synthetic operational records are kept separate from public pharmaceutical source records. They demonstrate database and analytical workflows and do not represent real pharmacy transactions.

Historical database snapshots must retain their original extraction dates and must not be presented as current counts after subsequent database changes.

The Advanced Data Quality figures apply only to their documented assessment populations. They are not automatically recalculated for all 21 database tables or subsequent synthetic operational records.

## 2.2 Data Source Integration & Expansion

**Status: IMPLEMENTATION AND SOURCE-TO-DATABASE VERIFICATION COMPLETED**

The Data Source Integration & Expansion workstream established five source integrations.

| Source | Integration Outcome |
|---|---|
| FDA openFDA / NDC | Source archive, ETL and PostgreSQL integration verified |
| DailyMed / SPL | Extraction, transformation, PostgreSQL loading and configured-scope reconciliation verified |
| CMS NPPES | Pharmacy organization subset loaded and source-to-database reconciliation passed |
| NLM RxNorm | Archive profiled; six PostgreSQL tables loaded and independently verified |
| NLM RxClass | API retrieval, PostgreSQL persistence and independent verification passed |

The integration workstream is documented separately in:

`research/source_integration/README.md`

Supporting documents include:

- `SOURCE_REGISTER.csv`
- `SOURCE_INVENTORY.md`
- `DATA_PROVENANCE.md`
- `INTEGRATION_PLAN.md`

The detailed source documentation preserves archive metadata, source versions, integration scope, table inventories, reconciliation evidence, and known limitations.

---

# 3. Project Architecture

## 3.1 Current Implementation Architecture

The existing implementation follows this data engineering workflow:

```text
PUBLIC DATA SOURCES
    |
    |-- FDA openFDA / NDC
    |-- DailyMed / SPL
    |-- CMS NPPES
    |-- NLM RxNorm
    |-- NLM RxClass API
    |
    v
SOURCE-SPECIFIC EXTRACTION
    |
    |-- Archive inspection
    |-- API retrieval
    |-- JSON parsing
    |-- CSV processing
    |-- XML parsing
    |-- Metadata and provenance
    |
    v
PYTHON TRANSFORMATION
    |
    |-- Parsing
    |-- Standardization
    |-- Identifier normalization
    |-- Relationship preservation
    |-- Deduplication
    |-- Validation
    |
    v
POSTGRESQL DATABASE
    |
    |-- FDA pharmaceutical products
    |-- Drug ingredients
    |-- Product packages
    |-- DailyMed labels
    |-- Label-product relationships
    |-- NPPES providers
    |-- Provider taxonomies
    |-- RxNorm concepts and terminology
    |-- RxNorm relationships and attributes
    |-- NDC crosswalks
    |-- RxClass catalogue
    |-- RxClass source versions
    |-- RxClass memberships
    |-- Operational database foundation
    |
    v
DATABASE AND SOURCE VALIDATION
    |
    |-- Primary key checks
    |-- Foreign key checks
    |-- Duplicate detection
    |-- Orphan detection
    |-- Source reconciliation
    |-- Identifier validation
    |-- Business rules
    |
    v
EXPLORATORY DATA ANALYSIS
    |
    |-- SQL analysis
    |-- Python / Pandas
    |-- Jupyter Notebooks
    |-- Figures and tables
    |
    v
ADVANCED DATA QUALITY
    |
    |-- Quality dimensions
    |-- Source reconciliation
    |-- Soda checks
    |-- Findings register
    |-- Quality scorecard
    |-- HTML dashboard
    |-- Power BI preparation
    |
    v
FINAL PORTFOLIO RELEASE
```

## 3.2 Implemented Data Engineering and Analytics Architecture

The implemented PharmacyOS architecture extends source-specific Python ETL and PostgreSQL with analytics engineering, data quality validation, and workflow orchestration.

```text
FDA + DAILYMED + NPPES + RXNORM + RXCLASS
                    |
                    v
          SOURCE-SPECIFIC PYTHON ETL
                    |
                    v
                POSTGRESQL
       Public Source and Operational Data
                    |
          +---------+---------+
          |                   |
          v                   v
      SODA CHECKS      GREAT EXPECTATIONS
          |                   |
          +---------+---------+
                    |
                    v
                 DBT CORE
       Staging / Intermediate / Core / Marts
                    |
                    v
             DBT MODEL TESTS
                    |
                    v
          ANALYTICAL POSTGRESQL
                    |
             +------+------+
             |             |
             v             v
       POWER BI       ANALYTICAL SQL
       Reporting      and Research
             |
             v
       PORTFOLIO OUTPUTS

          APACHE AIRFLOW
       Workflow Orchestration
       and Task Dependencies
```

Apache Airflow coordinates the implemented workflow components. Python remains responsible for source extraction and loading, while dbt manages analytical SQL transformations.

The operational database tables contain synthetic demonstration records and are not mixed with public-source pharmaceutical facts.

## 3.3 Architecture Responsibilities

| Component | Responsibility | Current Position |
|---|---|---|
| Python | Source extraction, parsing, transformation and loading | Implemented |
| PostgreSQL | Relational data storage, integrity constraints and analytical SQL | Implemented |
| Apache Airflow | Workflow scheduling, dependencies, retries and execution monitoring | DAG structure validated; runtime deployment pending |
| dbt Core | SQL transformations, analytical models, tests and lineage | Project parses; database-connected model execution pending |
| Soda Core | Source-oriented data quality validation | Implemented; 7/7 contracts PASS |
| Great Expectations | Expectation-based source and PostgreSQL batch validation | Validation checkpoints executed |
| PostgreSQL Migrations | Controlled and versioned database schema changes | Implementation structure established |
| pytest | Python ETL and utility testing | Implemented test framework |
| Power BI | Pharmaceutical and data-quality reporting | Native five-page report created and opened |
| Metabase | Interactive Pharmaceutical Intelligence Portal | Future development priority |
| GitHub Actions | Automated workflow validation | Airflow DAG runtime CI workflow available |
---

# 4. Public Data Sources

PharmacyOS currently integrates five public pharmaceutical and healthcare information sources.

## 4.1 FDA — openFDA National Drug Code Directory

**Official source:** https://open.fda.gov/apis/drug/ndc/

The FDA NDC dataset provides public drug listing information.

Integrated information includes:

- NDC identifiers
- Product names
- Labeler information
- Dosage forms
- Routes of administration
- Marketing categories
- Product marketing information
- Package information
- Ingredient relationships

The FDA source provides the foundation for the pharmaceutical product catalogue.

### Recorded Integration Evidence

| Metric | Result |
|---|---:|
| Source result occurrences | 138,921 |
| Unique product NDCs | 136,485 |
| Duplicate excess product occurrences | 2,436 |
| Package occurrences | 257,252 |
| Unique package NDCs | 257,248 |
| PostgreSQL products | 136,485 |
| PostgreSQL product packages | 257,248 |

Product and package identifiers were reconciled against the configured source extraction.

### Interpretation Boundary

NDC listing does not independently establish:

- FDA approval
- Commercial sales
- Clinical utilization
- Market share
- Current commercial availability

An NDC is not interchangeable with a product-level entity or a package-level entity. These data grains must remain distinct.

## 4.2 DailyMed — National Library of Medicine

**Official source:** https://dailymed.nlm.nih.gov/dailymed/app-support-web-services.cfm

DailyMed provides structured drug labeling information through Structured Product Labeling (SPL) records.

Integrated information includes:

- Drug labeling records
- Product relationships
- NDC crosswalk information
- Ingredient information
- SPL identifiers
- Label metadata
- Product-label associations

### Recorded Integration Evidence

| Metric | Result |
|---|---:|
| Outer archive members | 353 |
| Nested ZIP archives | 350 |
| Nested ZIP archives validated | 350 |
| XML documents parsed | 350 |
| XML parsing errors | 0 |
| PostgreSQL label records | 303 |
| Label-product relationship records | 426 |
| DailyMed ingredients in shared ingredient table | 218,302 |

The configured ETL scope includes prescription and OTC categories.

The source archive also contains animal, homeopathic, and other categories. These categories were outside the configured ETL scope.

The 47 source identifiers outside the configured scope must not be described as integrated records or unexplained data loss.

### Interpretation Boundary

DailyMed labeling relationships must be interpreted according to their source identifiers and document semantics.

A label record does not automatically establish that every associated product is clinically equivalent or currently marketed.

## 4.3 CMS — NPPES NPI Registry

**Official source:** https://npiregistry.cms.hhs.gov/registry/help-api

The National Plan and Provider Enumeration System provides public healthcare provider and organization information.

Integrated information includes:

- National Provider Identifier
- Provider and organization information
- Practice location information
- Healthcare taxonomy classifications
- Pharmacy-related organization classifications

### Recorded Integration Evidence

| Metric | Result |
|---|---:|
| Source main CSV records | 9,891,116 |
| Entity Type 2 records | 1,990,237 |
| Qualifying pharmacy records | 112,753 |
| Unique expected pharmacy providers | 112,753 |
| Expected taxonomy relationships | 187,237 |
| PostgreSQL providers | 112,753 |
| PostgreSQL taxonomy relationships | 187,237 |
| Missing provider identifiers | 0 |
| Extra provider identifiers | 0 |
| Missing taxonomy relationships | 0 |
| Extra taxonomy relationships | 0 |
| Primary-flag mismatches | 0 |

The current integration covers the configured pharmacy organization subset. It does not represent a complete integration of every NPPES provider category or every auxiliary NPPES archive component.

### Interpretation Boundary

NPI registration alone does not prove:

- Current pharmacy licensure
- Active business operations
- Actual dispensing activity
- Pharmacy ownership
- Commercial supplier relationships

NPPES taxonomy classifications must be interpreted within their source definitions and the configured extraction scope.

## 4.4 NLM — RxNorm

**Official source:** https://www.nlm.nih.gov/research/umls/rxnorm/

RxNorm provides normalized clinical drug terminology and relationships.

The integrated release is:

**RxNorm Full Prescribable — 7 December 2026**

Integrated information includes:

- RxNorm concepts
- Atoms and terminology representations
- Relationships between concepts
- Attributes
- NDC crosswalk information
- FDA package crosswalk information

### PostgreSQL Integration

| Table | Records |
|---|---:|
| `rxnorm_concepts` | 83,087 |
| `rxnorm_atoms` | 248,232 |
| `rxnorm_relationships` | 2,600,961 |
| `rxnorm_attributes` | 3,391,528 |
| `rxnorm_ndc_crosswalk` | 444,348 |
| `rxnorm_fda_package_crosswalk` | 336,580 |
| **Total** | **7,104,736** |

All six tables were independently verified after loading.

### NDC Crosswalk Validation

The crosswalk validation established:

- 336,580 FDA package crosswalk rows.
- 164,965 distinct FDA normalized NDC identifiers.
- 164,965 distinct RxNorm normalized NDC identifiers.
- 164,965 distinct FDA package identifiers represented in the validated crosswalk.
- 13,362 distinct RxNorm RXCUIs.
- Zero null FDA normalized NDC identifiers in the validated population.

The 164,965 distinct NDC matches represent direct source NDC assertions after documented normalization.

They must not be interpreted as 164,965 universally validated clinical equivalences between products.

The crosswalk preserves source relationship evidence and identifier context.

### Interpretation Boundary

RxNorm concepts, atoms, relationships, and attributes represent different terminology data grains.

An RxCUI must not be treated as interchangeable with an NDC, product package, ingredient, or SPL identifier.

## 4.5 NLM — RxClass

**Official source:** https://lhncbc.nlm.nih.gov/RxNav/APIs/RxClassAPIs.html

RxClass provides drug classification information and relationships between RxNorm drug concepts and classification systems.

The integration includes:

- Classification catalogue records
- Classification identifiers
- Classification names and types
- Source-version metadata
- Sampled drug-to-class membership relationships
- Relationship source information

### PostgreSQL Integration

| Table | Records |
|---|---:|
| `rxclass_classes` | 22,667 |
| `rxclass_source_versions` | 10 |
| `rxclass_memberships` | 327 |
| **Total** | **23,004** |

The classification catalogue covers 13 class types and the source-version table contains ten relationship-source records.

### Membership Validation Scope

Membership retrieval was performed for five sampled RxCUIs:

- `1000000`
- `1738495`
- `2572292`
- `477130`
- `999996`

Recorded membership counts:

| Query RxCUI | Returned Memberships |
|---|---:|
| 1000000 | 98 |
| 1738495 | 36 |
| 2572292 | 38 |
| 477130 | 57 |
| 999996 | 98 |
| **Total** | **327** |

Independent verification confirmed:

- 327 membership rows.
- Five sampled query RxCUIs.
- 16 distinct returned member RxCUIs.
- 102 distinct classes.
- Seven relationship sources represented.
- Zero incorrectly scoped rows.
- Zero memberships without a catalogue class.
- Zero duplicate natural membership keys.

### Interpretation Boundary

The 22,667 catalogue records do not represent 22,667 drug memberships.

Membership retrieval was limited to five sampled RxCUIs. The current integration must not be described as complete RxClass membership coverage.

The queried RxCUI and returned member RxCUI are stored separately because an API response can contain related concepts rather than only the exact queried concept.

## 4.6 Source Integration Principles

All five source integrations follow these principles:

- Preserve original source identifiers.
- Retain source provenance and release information where available.
- Preserve source-specific data grain.
- Document transformation and normalization rules.
- Distinguish source assertions from derived relationships.
- Avoid unsupported clinical or commercial interpretations.
- Retain unmatched and ambiguous records for investigation.
- Reconcile source-to-database populations within the configured scope.
- Avoid unnecessary re-extraction of already validated source data.

Detailed archive metadata, source hashes, scope definitions, and reconciliation evidence are maintained in `research/source_integration/`.

---

# 5. Current PostgreSQL Database Architecture

The expanded PostgreSQL database contains **21 tables**.

The table inventory consists of:

- Seven original populated FDA, DailyMed, and NPPES tables.
- Six RxNorm tables.
- Three RxClass tables.
- Five operational foundation tables.

## 5.1 FDA and Pharmaceutical Product Data

| Table | Purpose |
|---|---|
| `products` | Pharmaceutical product catalogue |
| `drug_ingredients` | Ingredient information and product relationships |
| `product_packages` | Product package information |

## 5.2 DailyMed Data

| Table | Purpose |
|---|---|
| `dailymed_labels` | DailyMed labeling records |
| `dailymed_label_products` | Relationships between labels and products |

## 5.3 Healthcare Provider Data

| Table | Purpose |
|---|---|
| `nppes_providers` | Healthcare provider and organization records |
| `nppes_provider_taxonomies` | Provider taxonomy classifications |

## 5.4 RxNorm Data

| Table | Purpose |
|---|---|
| `rxnorm_concepts` | Normalized RxNorm concept records |
| `rxnorm_atoms` | Source terminology atom representations |
| `rxnorm_relationships` | Relationships between RxNorm concepts |
| `rxnorm_attributes` | RxNorm concept and atom attributes |
| `rxnorm_ndc_crosswalk` | RxNorm NDC crosswalk information |
| `rxnorm_fda_package_crosswalk` | FDA package and RxNorm crosswalk information |

## 5.5 RxClass Data

| Table | Purpose |
|---|---|
| `rxclass_classes` | Drug classification catalogue |
| `rxclass_source_versions` | Classification source-version metadata |
| `rxclass_memberships` | Retrieved drug-to-class membership relationships |

## 5.6 Pharmacy Operations Data

| Table | Purpose |
|---|---|
| `suppliers` | Synthetic supplier demonstration records |
| `stock_lots` | Synthetic inventory lot demonstration records |
| `inventory_movements` | Synthetic inventory movement records |
| `sales` | Synthetic sales transaction records |
| `sale_items` | Synthetic sales item records |

All five operational tables have been populated with synthetic demonstration data.

The records support database relationship validation, operational data modeling, and technical demonstrations. They are not real supplier, purchase, sales, inventory, or demand records.

Synthetic operational data must remain clearly identified and separate from public pharmaceutical reference datasets.

---

# 6. Current Database Snapshot

The following figures represent the expanded PostgreSQL development snapshot recorded on 16 December 2026.

## 6.1 Original FDA, DailyMed and NPPES Tables

| Table | Records |
|---|---:|
| `products` | 136,485 |
| `drug_ingredients` | 218,302 |
| `product_packages` | 257,248 |
| `dailymed_labels` | 303 |
| `dailymed_label_products` | 426 |
| `nppes_providers` | 112,753 |
| `nppes_provider_taxonomies` | 187,237 |
| **Subtotal** | **912,754** |

## 6.2 RxNorm Tables

| Table | Records |
|---|---:|
| `rxnorm_concepts` | 83,087 |
| `rxnorm_atoms` | 248,232 |
| `rxnorm_relationships` | 2,600,961 |
| `rxnorm_attributes` | 3,391,528 |
| `rxnorm_ndc_crosswalk` | 444,348 |
| `rxnorm_fda_package_crosswalk` | 336,580 |
| **Subtotal** | **7,104,736** |

## 6.3 RxClass Tables

| Table | Records |
|---|---:|
| `rxclass_classes` | 22,667 |
| `rxclass_source_versions` | 10 |
| `rxclass_memberships` | 327 |
| **Subtotal** | **23,004** |

## 6.4 Historical Operational Table Snapshot

The following counts belong to the historical PostgreSQL snapshot recorded on 16 December 2026, before the subsequent synthetic operational data load.

| Table | Historical Records |
|---|---:|
| `suppliers` | 0 |
| `stock_lots` | 0 |
| `inventory_movements` | 0 |
| `sales` | 0 |
| `sale_items` | 0 |
| **Historical Subtotal** | **0** |

These figures must not be interpreted as the current operational table counts.

## 6.5 Database Snapshot Interpretation

The 16 December 2026 database snapshot contained 21 tables and 8,040,494 stored rows.

This historical snapshot predates the later synthetic operational demonstration data load.

The historical total must not be presented as the current database-wide row count.

Rows across pharmaceutical products, packages, ingredients, terminology concepts, terminology relationships, labels, and provider records have different data grains. Their sum is not a count of unique products, drugs, or clinical entities.

Current operational row counts should be published only after a fresh PostgreSQL inventory has been exported and verified.

---

# 7. ETL Framework

PharmacyOS uses source-specific Python extraction, transformation, and loading implementations.

The five source integrations do not all use the same extraction mechanism. Archive processing, structured file parsing, and API retrieval are handled according to source format.

## 7.1 Source Integration Components

| Source | Extraction Method | Transformation | PostgreSQL Integration |
|---|---|---|---|
| FDA | JSON archive | Product, ingredient and package transformation | Verified |
| DailyMed | ZIP archives and XML | SPL parsing and configured category filtering | Verified within scope |
| NPPES | Large CSV archive | Pharmacy organization filtering and taxonomy consolidation | Verified within scope |
| RxNorm | Release archive and terminology files | Concept, atom, relationship, attribute and NDC processing | Six tables verified |
| RxClass | REST API | Class catalogue, source versions and sampled memberships | Three tables verified |

## 7.2 ETL Responsibilities

**Extraction**

- Read public datasets and source archives.
- Retrieve approved API resources.
- Process large files using appropriate streaming or batch techniques.
- Preserve raw source files and metadata.
- Record source versions and archive hashes where available.

**Transformation**

- Normalize source fields.
- Parse source identifiers.
- Standardize data types.
- Deduplicate records according to source-specific rules.
- Preserve source-level relationship semantics.
- Separate direct source assertions from derived or candidate relationships.
- Retain source coverage limitations.

**Loading**

- Load structured records into PostgreSQL.
- Use conflict-aware database operations where implemented.
- Preserve primary and foreign key relationships.
- Verify committed database records independently.
- Record processing information and ETL execution evidence.

## 7.3 Existing Technical Considerations

- Large FDA JSON datasets are processed using batch or streaming techniques.
- NPPES CSV datasets use chunk-based processing.
- DailyMed archives are inspected and XML documents parsed individually.
- RxNorm terminology files are processed according to their source structure.
- RxClass API retrieval uses source-defined response structures.
- Existing raw source archives are reused when available.
- Source-specific transformation logic is maintained separately where implemented.
- Database loading uses PostgreSQL-compatible Python database tools.

## 7.4 Implementation Boundaries

The five public source integrations are established through their documented source-specific extraction and transformation workflows.

The project also includes a data warehouse implementation structure, dbt analytical transformations, database migration components, Great Expectations validation, and an Apache Airflow DAG.

dbt parsing has passed; database-connected model execution remains pending.

The Airflow DAG passes 6/6 structural tests; runtime deployment and end-to-end pipeline execution remain pending.

Source-specific limitations and the distinction between public reference data and synthetic operational demonstration data remain part of the ETL documentation.

## 7.5 Remaining ETL Reliability Work

The following engineering controls will be incorporated into the final reliability release:

- End-to-end reproducibility.
- Idempotent loading verification.
- Source-to-target record reconciliation.
- Error handling and recovery.
- Batch failure management.
- Source snapshot tracking.
- Integration testing.
- Run-level audit documentation.
- Controlled source update procedures.

---

# 8. Database Validation, Source Reconciliation and Governance

Principal database integrity checks have been developed.

The validation framework covers:

- Primary key uniqueness.
- Foreign key relationships.
- Duplicate identifier detection.
- Orphan record detection.
- Required-field checks.
- Selected business rules.
- Source-to-database reconciliation.
- Identifier normalization.
- Relationship cardinality.
- Source coverage boundaries.

## 8.1 NPPES Primary Taxonomy Deduplication

**Resolution date:** 15 December 2026

**Status:** Resolved and verified

**ETL component:** `src/etl/nppes/transform.py`

### Root Cause

The NPPES source provides up to 15 taxonomy slots per provider.

The same NPI and taxonomy code can appear in multiple slots, sometimes with conflicting primary switch values (`Y` and `N`).

Sequential processing of duplicate taxonomy codes could allow a later `N` value to overwrite an earlier `Y` value during database upsert.

This caused inconsistencies between provider-level and taxonomy-level primary flags.

### ETL Correction

The transformation consolidates pharmacy taxonomy records by:

`(NPI, taxonomy_code)`

Repeated primary flags are combined using logical OR.

If any occurrence of a repeated taxonomy code is marked `Y`, the consolidated record retains:

`is_primary_taxonomy = True`

The correction is applied during transformation before database loading.

### Final Validation Evidence

| Control | Verified Result |
|---|---:|
| Repaired primary flag mismatches | 402 / 402 |
| Remaining mismatches among repaired records | 0 |
| Source-verified non-pharmacy primary records | 2,303 |
| These records with exactly one primary Y across 15 slots | 2,303 / 2,303 |
| Provider records | 112,753 |
| Taxonomy records | 187,237 |
| Orphan taxonomy records | 0 |
| Duplicate NPI-taxonomy keys | 0 |
| Multiple primary pharmacy taxonomy records | 0 |
| NPPES final controls | 13 / 13 PASS |

### Interpretation of the 2,303 Records

The 2,303 records are valid source classifications.

Each has exactly one primary `Y` across the 15 source taxonomy slots, but that primary code is outside the pharmacy taxonomy subset.

Their pharmacy-filtered taxonomy rows therefore correctly have no primary pharmacy taxonomy flag.

These records must not be classified as unresolved ETL defects.

## 8.2 RxNorm Crosswalk Validation

The RxNorm–FDA package crosswalk was independently validated.

The validation confirmed:

- 336,580 stored crosswalk rows.
- 164,965 distinct normalized FDA NDC identifiers.
- 164,965 distinct normalized RxNorm NDC identifiers.
- 13,362 distinct RxCUIs.
- Zero null normalized FDA NDC identifiers.
- No unexplained difference in the expected distinct NDC match population.

The validated result represents direct source NDC assertions under the documented normalization rules.

It does not establish universal clinical equivalence between all matched products.

## 8.3 RxClass Membership Validation

The RxClass integration was independently checked for:

- Class catalogue completeness relative to the retrieved API response.
- Source-version record persistence.
- Membership row persistence.
- Query RxCUI and returned member RxCUI separation.
- Catalogue membership references.
- Duplicate natural membership keys.
- Sampled API response scope.

The controlled integration passed all recorded checks.

The validation applies to the five sampled RxCUIs, not all 13,362 distinct RxCUIs represented in the RxNorm FDA crosswalk.

## 8.4 Source Coverage and Evidence Classification

All analytical relationships must retain their evidence category and source provenance.

| Evidence Category | Meaning |
|---|---|
| Direct Source Assertion | An association explicitly provided by an authoritative source |
| Source-Confirmed Relationship | A relationship supported by an identifiable source record or relationship definition |
| Exact Identifier Match | A matching identifier under a documented normalization rule |
| Candidate Match | A potential relationship identified through heuristic or similarity-based analysis |
| Unmatched | No supported relationship was identified |
| Review Required | Available evidence is insufficient or conflicting and requires investigation |

An exact identifier match does not automatically establish clinical equivalence.

A source-provided NDC association must retain its original evidence and source context.

RxClass query RxCUI values and returned member RxCUI values must remain separate.

Classification coverage must be calculated using actual membership records available in PostgreSQL, not the size of the class catalogue alone.

Candidate matches must never be included in confirmed relationship metrics unless independently validated.

## 8.5 Known Source Integration Limitations

The following limitations must remain visible in project documentation:

- FDA package-level `marketing_end_date` is present in the source but is not currently preserved in the existing package transformation.
- Four duplicate package NDC groups have conflicting `marketing_start_date` values. The current transformation retains the first occurrence after package-level deduplication; a date-selection policy remains a future review decision.
- DailyMed ETL is restricted to prescription and OTC categories. Other archive categories are outside the current integration scope.
- CMS NPPES integration covers the configured pharmacy organization subset rather than every provider record and auxiliary archive component.
- The local CMS NPPES archive is the November 2026 V2 release. A newer release assessment remains separate from the completed integration.
- RxNorm integration uses the 7 December 2026 Current Prescribable Content release, not the complete UMLS distribution.
- RxNorm NDC crosswalk matches represent source identifier assertions, not universal clinical equivalence.
- RxClass membership integration is limited to five sampled RxCUIs.
- The current RxClass integration does not constitute full membership extraction.
- Source-specific limitations must be reviewed before analytical metrics are published.

---

# 9. Exploratory Data Analysis

The project includes ten SQL and Python analytical modules.

## 9.1 EDA Modules

| Module | Research Area |
|---|---|
| 01 | Pharmaceutical Product Portfolio Analysis |
| 02 | Active Ingredient Analysis |
| 03 | Dosage Form Analysis |
| 04 | Route of Administration Analysis |
| 05 | Manufacturer Analysis |
| 06 | DailyMed Label Analysis |
| 07 | Product Package Analysis |
| 08 | Ingredient-Level Strength Analysis |
| 09 | NPPES Provider Analysis |
| 10 | Cross-Dataset Analysis |

## 9.2 EDA Architecture

| Directory | Purpose |
|---|---|
| `database/analysis/` | SQL analytical queries |
| `notebooks/eda/` | Jupyter exploratory analysis |
| `src/analysis/` | Reusable Python analysis modules |
| `reports/eda/figures/` | Analytical visualizations |
| `reports/eda/tables/` | Analytical output tables |
| `reports/eda/` | Consolidated analytical reports |

## 9.3 Existing EDA Deliverables

Representative generated Excel deliverables include:

- `cross_dataset_analysis_deliverables.xlsx`
- `07_product_packages_analysis.xlsx`
- `08_strength_analysis.xlsx`
- `manufacturer_portfolio_analysis.xlsx`
- `NPPES_Provider_Analysis_Tables.xlsx`
- `provider_data_quality_and_limitations.xlsx`

These are EDA outputs and must not be confused with the separate Advanced Data Quality Final Scorecard.

The final EDA acceptance process includes:

- Clean-kernel notebook execution.
- SQL-to-PostgreSQL reconciliation.
- Figure and table review.
- Duplicate and missing-value interpretation.
- Cross-dataset relationship verification.
- Consolidated report review.

**Current status:** Analytical modules and output workbooks have been developed; systematic verification and final sign-off remain part of the EDA completion process.

---

# 10. Advanced Data Quality

The Advanced Data Quality workstream extends basic database integrity validation into a structured, source-oriented quality assessment framework.

The framework evaluates four independent data quality dimensions:

- Completeness
- Uniqueness
- Validity
- Consistency

The assessment also incorporates source reconciliation, identifier matching, Soda quality checks, documented exceptions, and quality reporting.

## 10.1 Overall Assessment

**Overall Status: `PASS_WITH_LIMITATIONS`**

The assessment results indicate strong performance across the four evaluated quality dimensions. However, several source-level limitations remain documented.

| Assessment Metric | Result |
|---|---:|
| Overall Assessment | PASS_WITH_LIMITATIONS |
| Findings Register | 12 PASS, 3 REVIEW, 0 FAIL |
| Soda Contracts | 7 / 7 PASS |
| Quality Dimensions | 4 independently assessed |
| Completeness Exceptions | 35 |
| Remaining REVIEW Limitations | 3 |

No weighted composite quality score is asserted.

Each dimension is reported independently because the dimensions have different test populations, rules, and validation scopes.

**Scope note:** These figures belong to the recorded Advanced Data Quality assessment and its original validated populations. They are not a newly calculated assessment of all 21 current database tables.

## 10.2 Data Quality Dimension Results

| Dimension | Score (%) | Tested | Exceptions | Scope |
|---|---:|---:|---:|---|
| Completeness | 99.9984 | 2,158,192 | 35 | Critical fields across seven populated source tables |
| Uniqueness | 100.0000 | 912,912 | 0 | Seven populated primary-key checks |
| Validity | 100.0000 | 112,753 | 0 | NPI format and checksum validation only |
| Consistency | 100.0000 | 663,797 | 0 | Populated declared foreign-key relationships only |

## 10.3 Interpreting the Quality Scores

**Completeness — 99.9984%**

Completeness measures whether the evaluated critical data fields contain the expected values.

The score was calculated from 2,158,192 tested completeness observations, with 35 recorded exceptions.

The 35 recorded exceptions consist of:

- 16 missing `drug_ingredients.strength` values.
- 19 DailyMed label records with missing titles.

These exceptions are retained and documented rather than silently replaced with inferred values.

**Uniqueness — 100.0000%**

The uniqueness assessment evaluated 912,912 records across seven populated primary-key checks.

No duplicate primary keys were identified within the validated population.

This result demonstrates that the tested primary-key constraints were satisfied. It does not independently establish that every business-level entity is globally unique across all external sources.

**Validity — 100.0000%**

The validity assessment evaluated 112,753 NPPES provider records.

The implemented validation covered NPI format and checksum rules.

All tested records passed these specific checks.

This result must not be interpreted as proof that every attribute in every pharmaceutical or healthcare dataset has been validated.

**Consistency — 100.0000%**

The consistency assessment covered 663,797 records across populated, declared foreign-key relationships.

No orphan records were identified in the tested relationships.

The score applies to the declared and populated foreign-key relationships included in the assessment. It does not represent a complete evaluation of every possible business rule or semantic relationship across the platform.

## 10.4 Why Completeness Is Not a General Database Score

The completeness result of 99.9984% is a dimension-specific measure.

It represents the proportion of tested completeness observations that passed the defined assessment rules.

It is not:

- A percentage of all database columns.
- A percentage of all possible data quality rules.
- A measure of pharmaceutical product accuracy.
- A measure of FDA–DailyMed matching accuracy.
- A universal measure of database correctness.

The three 100% results are also restricted to their documented validation populations.

For this reason, PharmacyOS reports all four quality dimensions separately instead of combining them into an unsupported overall percentage.

## 10.5 Remaining REVIEW Limitations

Three source-level limitations remain documented in the recorded assessment.

| Finding | Status | Interpretation |
|---|---|---|
| FDA-003 | REVIEW | 158 database-only ingredient keys lack confirmed source provenance. The records are retained and are not deleted solely because they are absent from inspected source occurrences. |
| DM-003 | REVIEW | Six DailyMed labels lack product links, and 14 NDC occurrences are absent from the checked FDA snapshot. |
| DM-006 | REVIEW | Nineteen source SPL records have no usable direct document title: 15 absent and 4 empty. |

These findings represent documented source limitations and unresolved reconciliation questions.

They must not be converted into unsupported database relationships or inferred values.

## 10.6 Soda Quality Validation

The final Soda verification reported:

**7 / 7 contracts PASS**

Earlier execution evidence also recorded 50 / 50 checks as PASS.

Soda provides source-oriented data quality validation and complements database integrity checks and future dbt transformation tests.

The frameworks serve separate purposes:

- Database constraints validate relational integrity.
- Soda evaluates selected source-level quality expectations.
- dbt tests will validate transformation and analytical-model rules.
- pytest will validate Python ETL and processing logic.

## 10.7 Quality Assessment Methodology

The assessment follows these principles:

1. Each quality dimension is calculated using its defined test population and validation rules.
2. Exceptions remain visible and traceable.
3. Missing source information is not automatically treated as a transformation defect.
4. Unmatched source identifiers are retained for investigation.
5. Source-specific limitations are documented.
6. Quality scores are not combined into a weighted composite without a defensible methodology.
7. A passing result applies only to the scope of the executed checks.

## 10.8 Advanced Data Quality Deliverables

| Deliverable | Status |
|---|---|
| Final findings register | Generated |
| Quality dimension scores | Calculated and verified |
| Completeness detail table | Generated |
| Uniqueness detail table | Generated |
| Validity detail table | Generated |
| Consistency detail table | Generated |
| Soda final execution | 7 / 7 PASS |
| Great Expectations source checkpoints | 5 / 5 PASS |
| Great Expectations PostgreSQL batch checkpoints | 3 / 3 PASS |
| HTML Quality Dashboard | Updated |
| Final Data Quality Assessment | Updated |
| Remaining Work Assessment | Updated |
| Research Phase Handoff | Created |
| Power BI CSV Import Package | Prepared |
| Power Query M Files | Prepared |
| DAX Measures | Prepared |
| Native Power BI PBIX | Created, structurally validated, opened and visually reviewed |
| Excel Quality Scorecard | Generated and verified; nine worksheets |

**Assessment Conclusion**

The Advanced Data Quality assessment achieved `PASS_WITH_LIMITATIONS`.

The results demonstrate strong performance within the evaluated data quality dimensions, while preserving transparency around source coverage, incomplete fields, identifier reconciliation, and validation boundaries.

The assessment remains scoped to its documented populations and rules.
---

# 11. Pharmaceutical Intelligence Research

**Status: IMPLEMENTATION IN PROGRESS**

Pharmaceutical Intelligence Research extends the existing five-source integration foundation into reusable analytical models, data warehouse structures, terminology analysis, source reconciliation, and pharmaceutical intelligence reporting.

The implementation has progressed beyond initial planning and includes dbt analytics engineering, database migration preparation, Great Expectations validation components, Apache Airflow orchestration, and operational demonstration data.

## 11.1 Research and Engineering Domains

| ID | Domain | Implementation Direction |
|---|---|---|
| PI-01 | Product & Portfolio Intelligence | Product 360° and product portfolio models |
| PI-02 | Active Ingredient Intelligence | Ingredient and combination analysis |
| PI-03 | Strength & Formulation Intelligence | Strength, dosage form and route analysis |
| PI-04 | Therapeutic Class Intelligence | Source-backed classification analysis |
| PI-05 | FDA–DailyMed Intelligence | Identifier coverage and relationship analysis |
| PI-06 | Label Content Intelligence | Label metadata and content exploration |
| PI-07 | Responsible Firm Intelligence | Firm portfolio and entity resolution |
| PI-08 | Supplier & Inventory Intelligence | Synthetic operational demonstrations and future supported analytics |
| PI-09 | RxNorm Terminology Intelligence | Concept, atom and relationship analysis |
| PI-10 | RxClass Classification Intelligence | Catalogue and sampled membership analysis |

The research implementation must preserve the distinction between source facts, normalized relationships, analytical models, and synthetic operational demonstrations.

RxClass membership coverage remains limited to the documented five-RxCUI sample. The catalogue size must not be treated as complete drug membership coverage.

Research outputs must retain source provenance, analytical grain, relationship evidence, and documented limitations.

## 11.2 Product 360° Intelligence

The planned product analytical view will consolidate relevant information about a listed product:

- Product identity.
- Ingredient composition.
- Strength presentation.
- Dosage form.
- Route of administration.
- NDC identifiers.
- Package relationships.
- Responsible firm information.
- DailyMed label relationships.
- RxNorm concept relationships where supported.
- Therapeutic classification evidence where available.
- Source provenance.
- Validation and review status.

Product-level, ingredient-level, NDC-level, package-level, label-level, RxNorm-concept-level, and classification-level data grains must remain distinct.

## 11.3 Active Ingredient Intelligence

The research will investigate:

- Ingredients represented across the largest number of distinct listed products.
- Single-ingredient and combination product distribution.
- Ingredient diversity by dosage form.
- Strength presentation diversity.
- Ingredient combinations.
- Ingredient-to-firm relationships.
- Ingredient-to-therapeutic-class relationships.

## 11.4 Strength and Formulation Intelligence

The research will investigate:

- Strength distribution.
- Strength variations for the same ingredient.
- Dosage form diversity.
- Route diversity.
- Formulation exceptions.
- Strength parsing and normalization boundaries.

Original source strength expressions must be preserved.

Values with different units, denominators, or measurement contexts must not be directly compared as equivalent quantities.

## 11.5 Therapeutic Class Intelligence

The research will use the existing RxNorm and RxClass integrations as its starting point.

Planned analysis includes:

- Ingredient-to-class mapping.
- Product-to-class relationships where supported.
- Classification coverage.
- Class-level product portfolio analysis.
- Classification source and release tracking.
- Membership evidence review.
- Candidate and unresolved mapping review.
- Comparison of classification systems where appropriate.

The current RxClass membership sample is limited to five RxCUIs. Research must account for this limitation before reporting classification coverage.

Unverified product-name assumptions must not be used as definitive therapeutic classifications.

Additional membership extraction must be justified by a specific analytical requirement and approved before implementation.

## 11.6 FDA–DailyMed Intelligence

Planned analytical questions:

- What proportion of FDA-listed product records can be linked to DailyMed?
- Which identifiers support each relationship?
- How many NDC identifiers are associated with each SPL set?
- Can an NDC be linked to multiple label records?
- Which records remain unmatched?
- What source-level differences occur in product name, ingredient, strength and route?
- How do label versions change where historical data is available?

Relationship evidence will retain the categories:

- Exact Match
- Source-Confirmed Relationship
- Candidate Match
- Unmatched
- Review Required

Candidate text similarity must not automatically become a confirmed pharmaceutical association.

## 11.7 RxNorm Terminology Intelligence

Planned research questions:

- How are RxNorm concepts represented through atoms?
- Which terminology relationships connect ingredient, clinical drug, and branded drug concepts?
- How do concept types affect analytical interpretation?
- Which source attributes support product and ingredient analysis?
- What is the coverage of the existing FDA NDC crosswalk?
- Which NDC identifiers remain unmatched?
- How do RxNorm release changes affect terminology coverage?

RxNorm relationships must be interpreted according to their relationship types and source definitions.

## 11.8 RxClass Classification Intelligence

Planned research questions:

- Which classification systems are represented in the integrated class catalogue?
- How are class types distributed?
- Which source versions are available?
- Which RxNorm concepts have retrieved class memberships?
- How does membership coverage differ by relationship source?
- Which concepts have multiple class relationships?
- Which memberships require further validation?

The classification catalogue and drug membership records must be analyzed separately.

A class catalogue record does not prove that a specific drug belongs to that class.

## 11.9 Responsible Firm Intelligence

The project will analyze:

- Listed product portfolio by responsible firm.
- Ingredient diversity.
- Dosage form and route diversity.
- Firm-level DailyMed coverage.
- Source naming differences.
- Candidate firm-name similarities.

An FDA labeler must not automatically be interpreted as a legal manufacturer, corporate parent, or pharmacy supplier.

## 11.10 Supplier and Inventory Intelligence

The operational database tables are currently empty.

Any analysis based on them will require an explicitly documented synthetic dataset or future real operational data.

Potential analytical questions:

- Product count by supplier.
- Stock lots by supplier.
- Recorded inventory concentration.
- Near-expiry inventory.
- Product-to-supplier relationships.
- Inventory movement patterns.
- Historical demand or turnover, only when appropriate transaction data exists.

Synthetic operational data must be clearly labeled and kept separate from public pharmaceutical reference datasets.

---

# 12. dbt Analytics Engineering

**Status: DBT PARSING PASSED — DATABASE-CONNECTED MODEL EXECUTION PENDING**

dbt Core provides the analytics engineering framework for transforming the integrated PostgreSQL source data into reusable staging, intermediate, core, and analytical mart models.

Python remains responsible for source extraction and loading. dbt operates on data already available in PostgreSQL.

## 12.1 dbt Project Structure

The dbt architecture separates transformations into the following layers.

### Staging Layer

Naming convention: `stg_`

Responsibilities:

- Standardize source field names.
- Apply controlled type conversions.
- Preserve source values.
- Document source data grain.
- Prepare source tables for downstream transformations.

The project includes 21 source definitions and 21 staging model definitions.

### Intermediate Layer

Naming convention: `int_`

Responsibilities:

- Build reusable joins.
- Model identifier relationships.
- Preserve relationship cardinality.
- Prepare formulation attributes.
- Build source-matching evidence.
- Support terminology and classification relationships.
- Avoid unexpected join multiplication.

### Core Layer

Responsibilities:

- Consolidate reusable pharmaceutical entities.
- Preserve source provenance.
- Establish validated entity relationships.
- Provide consistent analytical foundations.

### Marts Layer

Naming convention: `mart_`

Responsibilities:

- Provide documented analytical models.
- Support SQL research and BI reporting.
- Present business-oriented analytical datasets.

Example analytical marts include:

- `mart_product_360`
- `mart_product_composition`
- `mart_ndc_reconciliation`
- `mart_dailymed_label_coverage`
- `mart_rxnorm_terminology`
- `mart_provider_directory`
- `mart_source_quality`

The implemented project scope and current model inventory should be treated as the authoritative source of completed model names.

## 12.2 dbt Tests and Documentation

The dbt project includes generic and custom test definitions.

Generic tests cover:

- `unique`
- `not_null`
- `relationships`
- `accepted_values`

Custom tests cover pharmaceutical-specific business rules, identifier relationships, model grain, source evidence, and unexpected join multiplication.

The project contains 161 declared test definitions. A previously recorded dbt test execution on 17 December 2026 reported 25/25 passing tests.

The declared test count and the executed test count are separate metrics. The 25 passing results must not be presented as proof that all 161 declared tests were executed.

## 12.3 dbt Build Status

The dbt project parses successfully.

**Model build status: Pending database-connected execution.**

The dbt implementation defines the project's analytical transformation architecture; execution against the configured PostgreSQL target remains pending.

Build and test results should be interpreted according to the specific models, targets, and execution records included in the corresponding run evidence.

The dbt project complements, rather than replaces, the original Python source ETL implementation.

## 12.4 dbt Responsibility Boundaries

| Component | Responsibility |
|---|---|
| Python ETL | Source extraction, parsing and loading |
| PostgreSQL | Relational storage and database integrity |
| Soda | Source-oriented data quality contracts |
| Great Expectations | Expectation-based source and batch validation |
| dbt models | SQL transformation and analytical data modeling |
| dbt tests | Analytical model validation |
| pytest | Python processing and utility logic |

The dbt dependency graph and model documentation provide traceability across analytical transformations.

---

# 13. Apache Airflow Workflow Orchestration

**Status: DAG IMPLEMENTED — RUNTIME DEPLOYMENT PENDING**

Apache Airflow is the selected workflow orchestration layer for the PharmacyOS engineering environment. The DAG source is implemented; runtime deployment and end-to-end execution remain pending.

Its responsibilities include coordinating quality validation and dbt transformation tasks, managing dependencies, and providing workflow execution visibility.

## 13.1 Implemented DAG

**DAG ID:** `pharmacyos_quality_and_dbt_pipeline`

The implemented workflow contains eight tasks:

1. Runtime preflight
2. Soda source quality validation
3. Great Expectations source quality validation
4. dbt staging build and tests
5. dbt intermediate build and tests
6. Great Expectations PostgreSQL batch validation
7. dbt core build and tests
8. dbt marts build and tests

Soda and Great Expectations source validation are configured as independent quality tasks. Subsequent transformation stages use task dependencies.

## 13.2 Airflow Responsibilities

- Workflow scheduling.
- DAG task dependencies.
- Task execution monitoring.
- Retry and failure handling.
- Run-level logging.
- Execution history.
- Controlled backfills.
- Pipeline status reporting.

## 13.3 Reliability and Execution Design

The implemented workflow architecture includes:

- Configurable external commands.
- Safe subprocess execution with `shell=False`.
- Command execution timeouts.
- Airflow task execution timeouts.
- Retry policies.
- Task failure handling.
- Controlled DAG run configuration.
- Manual development execution support.

Python remains responsible for source transformations. Airflow coordinates execution rather than duplicating ETL logic.

## 13.4 Runtime Status

- DAG source implementation: Completed.
- Static structural validation: Completed.
- Python syntax validation: Passed.
- Airflow DAG structural tests: 6/6 PASS; runtime deployment and end-to-end execution pending.
- dbt parsing: Passed; database-connected model execution pending.
- Quality validation components: Integrated into the orchestration design.

Runtime deployment and model-build status are distinct from the acceptance status of every possible scheduled production workflow. Claims about individual DAG run outcomes must be based on their corresponding Airflow execution records.

Airflow metadata storage remains separate from the PharmacyOS pharmaceutical business database.

---

# 14. PostgreSQL Advanced Analytics & Query Performance

**Status: PLANNED — NOT IMPLEMENTED AS A DEDICATED PERFORMANCE WORKSTREAM**

PostgreSQL will be developed beyond basic relational storage and SQL querying.

The goal is to demonstrate practical database optimization, workload analysis, search capabilities, and execution-plan interpretation.

## 14.1 Query Performance Lab

Four benchmark scenarios are planned.

| Query ID | Scenario | Technical Focus |
|---|---|---|
| QP-01 | Product–Ingredient–Package analysis | Join cardinality and aggregation |
| QP-02 | FDA–DailyMed matching | Join strategy and index use |
| QP-03 | Ingredient–Therapeutic Class–Formulation | CTEs, window functions and aggregation |
| QP-04 | DailyMed label text search | Full-text search and GIN indexing |

Each benchmark must include:

1. Baseline query.
2. Baseline execution plan.
3. Plan interpretation.
4. Optimization hypothesis.
5. Index or SQL change where justified.
6. Optimized execution plan.
7. Before-and-after measurements.
8. Technical interpretation and limitations.

## 14.2 EXPLAIN ANALYZE

The primary performance-analysis command will use:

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

Metrics to capture where applicable:

- Planning Time.
- Execution Time.
- Estimated Rows.
- Actual Rows.
- Shared Buffer Hits.
- Shared Buffer Reads.
- Temporary Reads and Writes.
- Scan methods.
- Join methods.
- Sort and aggregation operations.
- Index utilization.

Plans will be retained in JSON format and used to produce human-readable execution-plan reports.

Comparisons will use the same dataset and comparable conditions. Repeated measurements will be collected, and median execution time will be reported where practical.

`EXPLAIN ANALYZE` executes the statement. Mutating statements must not be used as ordinary performance experiments against protected source data.

## 14.3 PostgreSQL Capabilities

### pg_stat_statements

Planned workload monitoring:

- Frequently executed queries.
- Total and average execution time.
- Query workload patterns.
- High-cost SQL identification.

### pg_trgm

Planned similarity analysis:

- Candidate firm-name matching.
- Product-name variation discovery.
- Entity-resolution review.
- GIN/GiST index experiments.

Similarity results will generate candidate relationships, not automatic confirmed entities.

### Full-Text Search

Planned DailyMed label search using:

- `tsvector`
- `tsquery`
- GIN indexes
- Relevant label metadata

### Views and Materialized Views

Reusable analytical views and materialized summaries will be evaluated based on query cost, refresh requirements, and data freshness.

### Index Strategy

Potential index types:

- B-tree.
- Composite B-tree.
- GIN.
- GiST.
- Trigram indexes.

Every optimization must have supporting baseline and post-optimization evidence.

Partitioning and advanced planner statistics will be evaluated only when data size and workload characteristics justify them.

## 14.4 Performance Deliverables

- QP-01 to QP-04 SQL scripts.
- Baseline execution-plan JSON.
- Optimized execution-plan JSON.
- Before-and-after measurement tables.
- Index strategy documentation.
- Performance screenshots.
- `PERFORMANCE_REPORT.md`.

---

# 15. Interactive Business Intelligence

The project will use different BI tools for different analytical purposes.

## 15.1 Metabase — Pharmaceutical Intelligence Portal

**Status: PLANNED**

Metabase will provide the main interactive research environment.

Five dashboard areas are planned.

### Dashboard 1 — Pharmaceutical Overview

- Listed product counts.
- Distinct NDC identifiers.
- Package counts.
- Ingredient coverage.
- DailyMed label coverage.
- Responsible firm counts.
- RxNorm terminology coverage.
- RxClass membership coverage.
- Source update information.

### Dashboard 2 — Product & Therapeutic Portfolio

- Product portfolio by therapeutic classification.
- Product type distribution.
- Brand/generic classification.
- Dosage form and route distribution.
- Product-level navigation.
- Product 360° analytical detail.

### Dashboard 3 — Ingredient & Formulation Explorer

- Ingredient search.
- Ingredient-to-product relationships.
- Combination products.
- Strength presentations.
- Dosage form and route comparisons.
- Normalization exception records.

### Dashboard 4 — Firm & Supply Intelligence

- Responsible firm portfolios.
- Firm-to-product relationships.
- Firm-to-ingredient relationships.
- Supplier product portfolios.
- Inventory distribution.
- Near-expiry stock analysis where data supports it.
- Supplier concentration.

### Dashboard 5 — FDA–DailyMed and Classification Intelligence

- Label coverage.
- Exact and source-confirmed relationships.
- Candidate and unmatched records.
- NDC-to-SPL relationships.
- RxNorm concept relationships.
- RxClass classification coverage.
- Label metadata.
- Source discrepancies.
- Searchable label content.

### Interactive Design

The portal will aim to support:

- Dashboard filters.
- Cross-filtering.
- Click-through navigation.
- Product and ingredient detail pages.
- Searchable tables.
- Saved SQL questions.
- Contextual explanatory cards.
- Source references.
- Methodology notes.
- Metric definitions and limitations.

The intended result is a multi-section intelligence portal rather than a static chart collection.

A dedicated read-only PostgreSQL account will be used for Metabase. Access will be restricted to approved analytical views and schemas.

## 15.2 Power BI — Pharmaceutical Intelligence Reporting

**Status: NATIVE V3 PBIX CREATED, STRUCTURALLY VALIDATED, OPENED AND VISUALLY REVIEWED**

The native Power BI V3 report contains five report pages and 37 visual definitions:

1. Executive Overview
2. Database Intelligence
3. Source Integration
4. Data Quality
5. Provider Intelligence

The report is available as a native `.pbix` deliverable and is included in the project portfolio.

The report provides an executive and analytical view of the integrated pharmaceutical and healthcare data platform.

The five-page report is also represented by individual screenshots in the GitHub README visual gallery.

The report is a portfolio deliverable and is not represented as a continuously refreshed production reporting service.
---

# 16. Data Quality, Testing and Research Governance

The project will retain separate validation responsibilities across the pipeline.

| Framework | Responsibility |
|---|---|
| Database constraints | Structural relational integrity |
| Soda Core | Source-oriented data quality checks |
| Great Expectations | Expectation-based source and PostgreSQL batch validation |
| dbt Tests | Transformation and analytical-model validation |
| pytest | Python ETL and utility tests |
| SQLFluff | SQL syntax/style and linting |
| GitHub Actions | Automated validation workflows |

## 16.1 Required Analytical Controls

- Source provenance.
- Explicit data grain.
- Identifier preservation.
- Primary and foreign key integrity.
- Nullability and uniqueness.
- Relationship cardinality.
- Duplicate amplification detection.
- Source reconciliation.
- Candidate matching review.
- Data freshness and version tracking where available.
- Classification evidence.
- Terminology relationship interpretation.
- Source-specific coverage boundaries.

Every important metric must have:

1. Metric name.
2. Business definition.
3. SQL calculation logic.
4. Source model.
5. Analytical grain.
6. Inclusion and exclusion rules.
7. Known limitations.

## 16.2 Terminology and Interpretation Boundaries

The project must preserve these distinctions:

- Product is not the same as NDC.
- NDC is not the same as package.
- Ingredient is not the same as product.
- RxNorm concept is not the same as RxNorm atom.
- RxNorm RXCUI is not the same as NDC.
- RxClass catalogue membership is not the same as a drug membership assertion.
- FDA labeler is not necessarily the legal manufacturer.
- Responsible firm is not the same as pharmacy supplier.
- NDC listing does not establish FDA approval.
- Listed product count is not sales volume.
- Listed product count is not market share.
- Recorded inventory is not automatically equivalent to demand or consumption.
- NPI registration does not independently establish current pharmacy licensure.

Unmatched or ambiguous relationships must be reported, not silently inferred.

## 16.3 Research and Implementation Governance

The Pharmaceutical Intelligence implementation phase has progressed into data warehouse engineering, dbt model development, database migration work, Great Expectations validation, and Airflow workflow orchestration.

The project owner has authorized the implementation work within the documented project scope.

Implementation governance continues to require:

- Readable and version-controlled database migrations.
- Controlled schema changes.
- Source and target data-grain documentation.
- Explicit separation of public-source and synthetic operational data.
- Independent verification of database changes.
- Separate responsibilities for PostgreSQL constraints, Soda, Great Expectations, dbt tests, and pytest.
- Reproducible dbt builds.
- Documented Airflow workflow configuration.
- Clear handling of PASS, REVIEW, and FAIL quality outcomes.
- Updated technical and portfolio documentation.

Further scope expansion and production deployment decisions require separate review and authorization.

The existence of completed implementation components does not imply that every proposed future research domain or production capability has been delivered.

---

# 17. Development Automation and Infrastructure

The following tools support the Pharmaceutical Intelligence and final release workstreams. Some engineering foundations have already been prepared; their runtime deployment or full implementation remains subject to the status statements below.

## SQLFluff

**Purpose:**

- SQL linting.
- Formatting consistency.
- dbt model SQL checks.
- Reproducible SQL coding standards.

**Status:** Planned.

## GitHub Actions

**Purpose:**

- Automated SQL linting.
- dbt parsing and compilation.
- dbt model tests.
- Airflow DAG validation.
- Python unit testing.
- Development build validation.

**Status:** Planned.

## Docker Compose

**Purpose:**

- Reproducible local PostgreSQL environment.
- Metabase development environment.
- Airflow development environment.
- Consistent local service configuration.

**Status:** Planned for expanded local development.

## pytest

**Purpose:**

- ETL function tests.
- Transformation and parsing validation.
- Data normalization tests.
- Airflow helper and workflow utility tests.

**Status:** Existing project test framework; expanded coverage planned.

## Optional Workflow Enhancement — Dagster

Dagster may be evaluated later if a separate orchestration architecture becomes useful.

It is not a required component of the initial platform because Apache Airflow is the selected workflow orchestration framework.

Additional tools such as Kafka, Spark, Kubernetes, Neo4j, and separate data catalog platforms are not currently required.

The priority is to demonstrate reliable, measured, documented use of the selected technologies rather than maximizing the number of tools in the stack.

---


## Workflow Orchestration — Apache Airflow

PharmacyOS includes an implemented Apache Airflow DAG designed to coordinate pharmaceutical data quality validation and dbt transformations; runtime deployment and end-to-end execution remain pending.

### Implemented DAG

**DAG ID:** `pharmacyos_quality_and_dbt_pipeline`

The DAG defines eight tasks covering runtime preflight, Soda validation, Great Expectations source validation, dbt staging, intermediate, core and mart processing, and PostgreSQL batch validation.

### Reliability Design

- Configurable external commands.
- Safe subprocess execution with `shell=False`.
- Command and task execution timeouts.
- Retry policy.
- Centralized failure handling.
- Controlled DAG run configuration.
- Task dependency management.

### Implementation Status

- DAG source implementation: Completed.
- Static structural validation: Completed.
- Python syntax validation: Passed.
- Airflow DAG structural tests: 6/6 PASS; runtime deployment and end-to-end execution pending.
- dbt parsing: Passed; database-connected model execution pending.

The Airflow DAG Runtime CI workflow provides an automated validation path for the orchestration code.

Runtime deployment should not be confused with a claim that every future recurring production schedule or every proposed source-to-analytics task has been implemented.


## Incremental ETL Engineering Readiness

**Status: ISOLATED ENGINEERING VALIDATION PASSED — DEPLOYMENT NOT APPROVED**

PharmacyOS includes an incremental ETL control design intended to support reliable batch processing, source watermarks, change detection, checkpoints, record-state tracking, and execution auditing.

### Python Control Components

The following engineering components have been developed:

- Batch management.
- Watermark management.
- Change detection.
- Checkpoint management.
- ETL audit logging.

**Validation evidence:**
- Python incremental ETL control tests: 28 passed.
- Control components remain prototypes and are not yet fully integrated with persistent production database operations or existing source ETL pipelines.

### Database Control Architecture

A versioned control-table migration was validated exclusively in the isolated incremental ETL test database.

Validated database objects:
- 5 control tables.
- 5 foreign keys.
- 14 indexes.
- 2 functions.
- 1 trigger.

Isolated database validation included:
- Migration application.
- Constraint and relationship validation.
- Concurrent running-batch protection.
- Terminal batch immutability.
- Watermark advancement controls.
- Stale watermark rejection.
- Failed-batch watermark protection.
- Migration rollback.
- Clean reapplication.

### Runtime Security Validation

A dedicated runtime role was tested in the isolated environment.

Validated controls:
- No superuser privilege.
- No database creation privilege.
- No role creation privilege.
- No direct watermark update privilege.
- No batch deletion privilege.
- Approved batch operations and watermark function execution.

**Security limitation:** The isolated migration owner was a superuser. A production-like non-superuser migration and function-owner model still requires independent validation.

### Source Incrementalization Scope

Initial engineering scope:
- FDA.
- DailyMed.
- CMS NPPES.

Current limitations:
- FDA and NPPES extraction still reads full source snapshots.
- Record-level change detection can reduce downstream processing but does not yet establish fully incremental source extraction.
- DailyMed archive member-level change detection remains a planned enhancement.
- RxNorm and RxClass are outside the initial incremental extraction scope.

### Deployment Restrictions

All database migration, concurrency, rollback, and runtime-role tests described above were performed in the isolated test environment.

The production PharmacyOS database and existing source ETL pipelines were not modified by these engineering validation activities.

Before deployment, the project requires:
- Persistent database integration for Python control components.
- Production-like migration and function ownership.
- Production credential and permission validation.
- Operational retry and recovery procedures.
- Backup and restore validation.
- Production deployment review and explicit approval.

The final engineering readiness report is maintained at:

`implementation/engineering_readiness/incremental_etl_design/INCREMENTAL_ETL_ENGINEERING_READINESS_FINAL.md`

**Engineering decision: PASS WITH DEPLOYMENT LIMITATIONS.**

This status does not indicate production deployment or production readiness.
# 18. Technology Stack

## 18.1 Current or Established Technologies

| Technology | Purpose | Status |
|---|---|---|
| Python 3.14 | ETL and analytical processing | Core implementation |
| PostgreSQL 17 | Relational database | Implemented |
| SQL | Querying and analysis | Implemented |
| Pandas | Data transformation and analysis | Implemented |
| NumPy | Numerical computing | Used in analytical environment |
| SQLAlchemy | Database connectivity | Existing implementation |
| Psycopg | PostgreSQL driver | Existing implementation |
| ijson | Streaming large JSON datasets | Existing implementation |
| Requests | HTTP and API retrieval | Existing environment |
| Jupyter Notebook | Source integration and exploratory analysis | Implemented |
| Matplotlib | Visualization | Implemented |
| Seaborn | Statistical visualization | Used in EDA |
| Soda Core | Data quality validation | 7 / 7 contracts PASS |
| Great Expectations | Expectation-based validation | Source checkpoints: 5/5 PASS (35 expectations); PostgreSQL batch checkpoints: 3/3 PASS |
| Git / GitHub | Version control | Project foundation |
| python-dotenv | Environment configuration | Existing environment |
| pytest | Automated testing | Existing framework; expanded coverage planned |

## 18.2 Integrated Data Sources

| Source | Role | Integration Status |
|---|---|---|
| FDA openFDA / NDC | Product and package information | Integrated |
| DailyMed / SPL | Drug labeling information | Integrated within configured scope |
| CMS NPPES | Pharmacy organization information | Integrated within configured scope |
| NLM RxNorm | Drug terminology and NDC crosswalks | Integrated |
| NLM RxClass | Drug classification catalogue and sampled memberships | Integrated with limited membership coverage |

## 18.3 Technology Position

| Technology | Purpose | Current Status |
|---|---|---|
| dbt Core | Analytics engineering and SQL transformations | Project parses; database-connected model execution pending |
| dbt-postgres | PostgreSQL adapter | Installed in isolated dbt environment |
| Apache Airflow | Workflow orchestration | DAG implemented; runtime deployment pending |
| Soda Core | Source-level quality validation | 7/7 contracts PASS |
| Great Expectations | Expectation-based validation | Source and PostgreSQL batch checkpoints executed |
| PostgreSQL Migrations | Controlled schema evolution | Implementation structure established |
| Metabase | Pharmaceutical Intelligence Portal | Future development priority |
| pg_stat_statements | PostgreSQL workload monitoring | Future performance work |
| pg_trgm | Similarity search and entity resolution | Future performance work |
| PostgreSQL Full-Text Search | DailyMed label search | Future performance work |
| SQLFluff | SQL linting | Future enhancement |
| GitHub Actions | CI validation | Airflow DAG runtime CI workflow available |
| Docker Compose | Reproducible development services | Environment-specific deployment documentation |

Tool inclusion does not imply that every optional capability or future enhancement is already deployed.

---

# 19. Target Repository Structure

The following structure describes the intended professional organization of the repository.

Existing folders and files must be inspected before moving or restructuring any assets.

```text
pharmacy-management-system/
|
|-- data/
|   |-- raw/
|   |-- processed/
|   |-- staging/
|   |-- sample/
|   |-- synthetic/
|
|-- database/
|   |-- schema.sql
|   |-- seeds/
|   |-- validation/
|   |-- analysis/
|   |-- indexes/
|   |-- er_diagram/
|
|-- src/
|   |-- etl/
|   |   |-- common/
|   |   |-- fda/
|   |   |-- dailymed/
|   |   |-- nppes/
|   |   |-- rxnorm/       # Future reusable package if required
|   |   |-- rxclass/      # Future reusable package if required
|   |   |-- run_pipeline.py
|   |
|   |-- validation/
|   |-- analysis/
|
|-- notebooks/
|   |-- eda/
|
|-- research/
|   |-- source_integration/
|   |   |-- README.md
|   |   |-- SOURCE_REGISTER.csv
|   |   |-- SOURCE_INVENTORY.md
|   |   |-- DATA_PROVENANCE.md
|   |   |-- INTEGRATION_PLAN.md
|   |   |-- 01_source_discovery_and_metadata.ipynb
|   |
|   |-- pharmaceutical_intelligence/
|       |-- README.md
|       |-- reports/
|       |-- notebooks/
|       |-- figures/
|       |-- findings/
|
|-- reports/
|   |-- eda/
|   |   |-- figures/
|   |   |-- tables/
|   |
|   |-- quality/
|   |   |-- dashboard/
|   |   |-- tables/
|   |   |-- _backups/
|   |
|   |-- powerbi/
|       |-- Advanced_Data_Quality/
|
|-- dbt/
|   |-- dbt_project.yml
|   |-- packages.yml
|   |-- models/
|   |   |-- staging/
|   |   |-- intermediate/
|   |   |-- marts/
|   |-- macros/
|   |-- tests/
|   |-- snapshots/
|   |-- seeds/
|   |-- analyses/
|
|-- data_quality/
|   |-- soda/
|       |-- checks/
|
|-- orchestration/
|   |-- airflow/
|       |-- dags/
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
|   |
|   |-- power_bi/
|       |-- dashboards/
|       |-- screenshots/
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
|-- logs/
|
|-- docker-compose.yml
|-- requirements.txt
|-- .env.example
|-- .gitignore
|-- README.md
```

Not all proposed directories currently exist. They will be created as their corresponding workstreams begin.

## 19.1 Repository Management Principles

- Do not move existing ETL, database, or validation files without inspecting their dependencies.
- Do not duplicate source data unnecessarily.
- Do not commit large raw datasets.
- Do not commit private API keys or database credentials.
- Keep synthetic and public-source data clearly separated.
- Keep generated reports distinct from raw data and executable code.
- Keep the root README focused on overall project status and architecture.
- Maintain a dedicated README for detailed Data Source Integration & Expansion.
- Maintain a separate README for Pharmaceutical Intelligence Research when that phase is approved.

---

# 20. Environment Setup

## 20.1 Current Development Requirements

- Python 3.14.
- PostgreSQL 17.
- Git.
- Jupyter Notebook.

Additional dependencies for the planned architecture will be installed in compatible, separately documented environments.

## 20.2 Local Environment

Create a virtual environment:

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the existing project dependencies:

```bash
pip install -r requirements.txt
```

Configure local environment variables using `.env.example` as a reference.

The PostgreSQL database configuration must remain local and must not be committed to Git.

## 20.3 Existing dbt Environment and Configuration

The dbt environment is isolated from the main Python 3.14 environment.

- Dedicated environment: `implementation/.venv-dbt`
- Python version: 3.12.16
- dbt Core: 1.11.17
- dbt-postgres: 1.11.0
- dbt parsing: passed
- Database-connected model execution: pending

The dbt profile is maintained outside the project repository:

```text
%USERPROFILE%\.dbt\profiles.yml
```

Database credentials are supplied through environment variables or approved local secret configuration.

## 20.4 Apache Airflow Runtime

Apache Airflow runtime deployment remains pending; the DAG source and structural tests have been prepared in the dedicated workflow workspace.

The planned Airflow runtime environment is intended to remain separate from the main PharmacyOS Python environment.

The Airflow environment coordinates the implemented quality-validation and dbt workflow components.

Environment-specific configuration, connections, and secrets must remain outside Git-tracked credential files.
---

# 21. Development Roadmap

## Phase 1 — Data Engineering Foundation

- [x] PostgreSQL database setup.
- [x] Initial relational database schema.
- [x] FDA extraction, transformation, and loading implementation.
- [x] DailyMed extraction, transformation, and loading implementation.
- [x] NPPES extraction, transformation, and loading implementation.
- [x] Large-file and batch processing foundation.
- [x] Initial database integration.
- [x] ETL logging and audit foundation.

**Status: Core implementation established.**

## Phase 1B — Data Source Integration & Expansion

- [x] FDA source archive assessment and PostgreSQL reconciliation.
- [x] DailyMed archive assessment and configured-scope reconciliation.
- [x] CMS NPPES pharmacy organization integration and reconciliation.
- [x] RxNorm archive profiling.
- [x] RxNorm concept, atom, relationship and attribute integration.
- [x] RxNorm NDC crosswalk integration.
- [x] RxNorm–FDA package crosswalk validation.
- [x] RxClass API assessment.
- [x] RxClass classification catalogue integration.
- [x] RxClass source-version integration.
- [x] RxClass sampled membership integration.
- [x] Independent PostgreSQL verification.
- [x] Five-source register update.
- [x] Source inventory update.
- [x] Data provenance update.
- [x] Integration plan update.

**Status: IMPLEMENTATION AND SOURCE-TO-DATABASE VERIFICATION COMPLETED.**

The source integration documentation is maintained under `research/source_integration/`.

## Phase 2 — Database Validation Foundation

- [x] Primary and foreign key validation.
- [x] Orphan record checks.
- [x] Duplicate identifier checks.
- [x] Product and ingredient relationship validation.
- [x] Selected required-field and null checks.
- [x] Database integrity reporting.
- [x] NPPES primary taxonomy reconciliation.

**Status: Principal validation work developed and NPPES reconciliation verified.**

## Phase 3 — Exploratory Data Analysis

- [x] Ten analytical modules developed.
- [x] SQL analysis framework.
- [x] Python analysis framework.
- [x] EDA output tables.
- [x] Analytical Excel workbooks generated.
- [ ] Execute all ten notebooks from clean kernels.
- [ ] Complete output-to-database reconciliation.
- [ ] Review final figures and generated tables.
- [ ] Complete consolidated EDA report verification.

**Status: Developed; systematic verification and sign-off remain.**

## Phase 4 — Advanced Data Quality

- [x] Quality findings register.
- [x] Completeness, uniqueness, validity, and consistency scoring.
- [x] FDA and DailyMed reconciliation assessment.
- [x] NPPES controls.
- [x] Soda final execution: 7 / 7 PASS.
- [x] Great Expectations source checkpoints: 5 / 5 PASS.
- [x] Great Expectations PostgreSQL batch checkpoints: 3 / 3 PASS.
- [x] HTML Quality Dashboard.
- [x] Final quality assessment and remaining-work documentation.
- [x] Research phase handoff.
- [x] Power BI import preparation package.
- [x] Final Excel Quality Scorecard verified.
- [x] Native Power BI report created, validated, opened and visually reviewed.

**Assessment:** `PASS_WITH_LIMITATIONS` — 12 PASS, 3 REVIEW, 0 FAIL.

## Phase 5 — Pharmaceutical Intelligence Engineering

**Status: IMPLEMENTATION IN PROGRESS**

- [x] Pharmaceutical data modeling preparation.
- [x] Data warehouse implementation structure established.
- [x] dbt project configuration and source definitions.
- [x] dbt staging model definitions.
- [x] dbt test definitions.
- [ ] dbt database-connected model execution.
- [x] Database migration implementation structure.
- [x] Great Expectations source and PostgreSQL batch validation.
- [x] Apache Airflow DAG implementation.
- [ ] Apache Airflow runtime deployment and end-to-end execution.
- [x] Synthetic operational demonstration data loaded into five operational tables.
- [x] Complete remaining model-level and data reconciliation evidence.
- [x] Finalize performance experiments.
- [x] Evaluate Metabase Pharmaceutical Intelligence Portal.
- [x] Complete final analytical documentation and release review.

The dbt project contains 21 source definitions, 21 staging model definitions, and 161 declared test definitions. A recorded 17 December 2026 execution reported 25/25 passing dbt tests. The declared and executed test populations must remain separate.

## Phase 6 — Final Portfolio Release

- [x] Five-source integration documentation.
- [x] Advanced Data Quality assessment.
- [x] Native Power BI report and five-page visual gallery.
- [x] PostgreSQL architecture visual.
- [ ] dbt database-connected model execution.
- [ ] Airflow runtime deployment and end-to-end execution.
- [x] Synthetic operational demonstration data load.
- [x] Final review of technical documentation consistency.
- [x] Final database snapshot and row-count export.
- [x] Final GitHub repository and backup verification.
- [x] Final portfolio release review.

**Expected outcome:** A reproducible, documented, and evidence-based pharmaceutical data engineering and intelligence platform.

## Future Expansion — International Pharmaceutical Data Integration

- [ ] European Medicines Agency data integration.
- [ ] National medicines registry connectors.
- [ ] International product identifier mapping.
- [ ] Regional pharmaceutical data standardization.
- [ ] Cross-country product portfolio analysis.

These are future expansion possibilities and are not current deliverables.

---

# 22. Project Limitations and Responsible Data Interpretation

PharmacyOS is an educational and professional portfolio-oriented data engineering prototype.

The project currently does not provide:

- Prescription processing or dispensing.
- Real patient or protected health information management.
- Insurance or PBM claims processing.
- Controlled-substance tracking.
- Real-time pharmacy inventory synchronization.
- Verified pharmacy licensure.
- Production-grade HIPAA compliance.
- Commercial pharmaceutical sales or market-share data.
- Clinical decision support or treatment recommendations.

The current database contains synthetic operational demonstration records in the supplier, stock lot, inventory movement, sales, and sales item tables.

These records are not real pharmacy purchasing, supplier delivery, sales, demand, or inventory transactions. They are used only to demonstrate database structures and analytical workflows.

---

# 23. Professional Portfolio Positioning

PharmacyOS is designed to demonstrate transferable technical capabilities across several data-related career paths.

| Target Role | Demonstrated Project Capabilities |
|---|---|
| Data Engineer | Python ETL, PostgreSQL, source integration and Airflow orchestration |
| Analytics Engineer | dbt models, SQL transformations, model builds, tests and lineage foundations |
| Data Analyst | SQL research, analytical questions, findings and visualization |
| BI Developer | Power BI, metric design and dashboard reporting |
| Database / SQL Analyst | Relational modeling, migration structures, query analysis and performance work |
| Data Quality Analyst | Soda, Great Expectations, reconciliation and quality reporting |
| Healthcare Data Analyst | Pharmaceutical and healthcare data interpretation |
| Pharmaceutical Data Analyst | Drug terminology, product relationships and classification evidence |
| Supply Chain Analyst | Synthetic supplier, inventory and operational data modeling demonstrations |

The underlying skills are applicable beyond pharmaceutical data.

Entity resolution, product modeling, data lineage, transformation testing, workflow orchestration, SQL optimization, and interactive analytics are also relevant to e-commerce, retail, SaaS, technology, logistics, and enterprise data platforms.

The project will prioritize demonstrated technical competence and evidence-based analytical work rather than technology accumulation.

---

# 24. Technical References

## FDA and Pharmaceutical Data

- [FDA openFDA](https://open.fda.gov/)
- [FDA National Drug Code Directory](https://www.fda.gov/drugs/drug-approvals-and-databases/national-drug-code-directory)
- [DailyMed Web Services](https://dailymed.nlm.nih.gov/dailymed/app-support-web-services.cfm)
- [NLM RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/)
- [NLM RxNorm Technical Documentation](https://www.nlm.nih.gov/research/umls/rxnorm/docs/index.html)
- [NLM RxClass API](https://lhncbc.nlm.nih.gov/RxNav/APIs/RxClassAPIs.html)

## Healthcare Provider Data

- [CMS NPPES](https://www.cms.gov/medicare/regulations-guidance/administrative-simplification/national-plan-provider-enumeration-system)
- [NPPES NPI Registry API](https://npiregistry.cms.hhs.gov/registry/help-api)

## PostgreSQL

- [PostgreSQL Documentation](https://www.postgresql.org/docs/current/)
- [EXPLAIN and Execution Plans](https://www.postgresql.org/docs/current/using-explain.html)
- [pg_stat_statements](https://www.postgresql.org/docs/current/pgstatstatements.html)
- [pg_trgm](https://www.postgresql.org/docs/current/pgtrgm.html)
- [Full-Text Search](https://www.postgresql.org/docs/current/textsearch.html)

## dbt

- [dbt Developer Hub](https://docs.getdbt.com/)
- [dbt PostgreSQL Setup](https://docs.getdbt.com/docs/local/connect-data-platform/postgres-setup)
- [dbt Build](https://docs.getdbt.com/reference/commands/build)
- [dbt Documentation](https://docs.getdbt.com/docs/build/view-documentation)

## Apache Airflow

- [Apache Airflow](https://airflow.apache.org/)
- [Airflow Documentation](https://airflow.apache.org/docs/)
- [DAG Concepts](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html)
- [Airflow Best Practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html)
- [Docker Compose Deployment](https://airflow.apache.org/docs/apache-airflow/stable/howto/docker-compose/index.html)

## Business Intelligence

- [Metabase Documentation](https://www.metabase.com/docs/latest/)
- [Metabase PostgreSQL Connection](https://www.metabase.com/docs/latest/databases/connections/postgresql)
- [Microsoft Power BI](https://learn.microsoft.com/en-us/power-bi/)

## Development and Testing

- [Soda Documentation](https://docs.soda.io/)
- [SQLFluff Documentation](https://docs.sqlfluff.com/)
- [GitHub Actions](https://docs.github.com/en/actions)
- [Docker Compose](https://docs.docker.com/compose/)
- [pytest](https://docs.pytest.org/)

---

# 25. Final Project Direction

PharmacyOS is being developed as a pharmaceutical data engineering and intelligence platform built around five integrated public pharmaceutical and healthcare data sources.

Its long-term workflow is:

**Public Data Sources → Source-Specific Python ETL → PostgreSQL → Database Validation → Exploratory Data Analysis → Advanced Data Quality → dbt Analytics Engineering → Airflow Orchestration → PostgreSQL Performance Engineering → Interactive Business Intelligence → Final Portfolio Release**

The project prioritizes:

- Reliable source integration.
- Correct pharmaceutical data modeling.
- Transparent identifier relationships.
- Documented data quality.
- Reusable analytical SQL.
- Reproducible data workflows.
- Database performance measurement.
- Meaningful research questions.
- Source-backed pharmaceutical classification.
- Interactive and understandable analytical outputs.

The five-source integration foundation is established. Advanced Data Quality has been assessed as `PASS_WITH_LIMITATIONS`. The data warehouse implementation, dbt project configuration (parsing passed; model execution pending), Great Expectations validation components, implemented Airflow DAG (structural tests 6/6 PASS; runtime deployment pending), synthetic operational data load, and native Power BI report are part of the implemented platform.

The remaining priority is to complete evidence-based technical documentation, final database reconciliation, performance evaluation, and portfolio release verification.

The final objective is to demonstrate the ability to design, build, validate, orchestrate, analyze, and communicate a pharmaceutical data engineering and intelligence platform.
---

**PharmacyOS — Pharmaceutical Data Engineering & Intelligence Platform**

*Integrating pharmaceutical domain knowledge with data engineering, analytics engineering, database performance, and business intelligence.*
