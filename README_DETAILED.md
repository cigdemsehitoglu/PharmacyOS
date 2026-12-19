# PharmacyOS
## Pharmaceutical Data Engineering & Intelligence Platform

**Portfolio Project | Pharmaceutical Data Engineering · Analytics Engineering · PostgreSQL · Data Quality · Business Intelligence**

**Project Status:** Five-Source Data Integration Established · Advanced Data Quality Under Release Finalization · Pharmaceutical Intelligence Research Planned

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

The next development stages focus on completing the Advanced Data Quality release and, after explicit authorization, expanding the platform into a pharmaceutical intelligence environment using dbt, Apache Airflow, advanced PostgreSQL capabilities, and interactive business intelligence.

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
| 05. Pharmaceutical Intelligence Research | dbt, advanced SQL, therapeutic classification, product intelligence and interactive analytics | Planned — not started |
| 06. Final Portfolio Release | Power BI PBIX, final reports, tests, documentation and repository release | In progress / pending |

## 2.1 Current Verified Position

The current expanded database and source integration position reflects work completed through 16 December 2026.

- Five public data sources have been integrated into PostgreSQL.
- The expanded relational database contains 21 tables.
- The original seven populated FDA, DailyMed, and NPPES tables remain part of the database.
- Six RxNorm tables have been created, loaded, and independently verified.
- Three RxClass tables have been created, loaded, and independently verified.
- RxNorm–FDA NDC crosswalk validation has passed.
- RxClass membership integration has passed its controlled sample validation.
- The five-source register and source documentation have been updated.
- Source archive metadata and provenance information have been documented.
- Ten EDA modules have been developed.
- NPPES taxonomy primary-flag reconciliation has been corrected and validated.
- The Advanced Data Quality assessment has an overall result of `PASS_WITH_LIMITATIONS` within its documented assessment scope.
- The recorded Advanced Data Quality findings register contains 12 PASS, 3 REVIEW and 0 FAIL findings.
- Seven Soda contracts have passed.
- Four quality dimensions have been calculated and verified for their respective assessment populations.
- The HTML Quality Dashboard and Power BI import preparation package have been updated.
- The native Power BI `.pbix` report has not yet been created and verified.
- The final Excel Quality Scorecard still requires successful creation and output verification.
- Pharmaceutical Intelligence Research has not started.

The Advanced Data Quality figures are not automatically applicable to all 21 tables. The original quality assessment used its own defined tables, populations, rules, and validation scope. RxNorm and RxClass integration does not retroactively expand those assessment populations.

The project will not be marked as fully released until all outstanding deliverables have been verified.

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

## 3.2 Target Architecture

The planned architecture expands the existing implementation with workflow orchestration, analytics engineering, advanced database functionality, and interactive analytical applications.

```text
FDA + DAILYMED + NPPES + RXNORM + RXCLASS
                    |
                    v
             APACHE AIRFLOW
          Workflow Orchestration
                    |
                    v
              PYTHON ETL
          Extract / Transform / Load
                    |
                    v
              POSTGRESQL
          Source and Relational Data
                    |
                    v
               SODA CHECKS
          Source-Level Quality
                    |
                    v
                 DBT CORE
          Analytics Engineering
          Staging / Intermediate / Marts
                    |
                    v
                DBT TESTS
          Transformation Validation
                    |
                    v
          POSTGRESQL ANALYTICS
          Views / Indexes / Search
          Materialized Views where useful
                    |
             +------+------+
             |             |
             v             v
          METABASE      POWER BI
        Research Portal Quality Reporting
             |             |
             +------+------+
                    |
                    v
           ANALYTICAL OUTPUTS
        Reports / Findings / Metrics
                    |
                    v
              FINAL RELEASE
```

The target architecture is a development plan. Technologies are not considered implemented until their respective workflows have been executed and verified.

## 3.3 Architecture Responsibilities

| Component | Responsibility |
|---|---|
| Python | Source extraction, parsing, transformation and database loading |
| PostgreSQL | Relational data storage, SQL analysis, joins, indexing and query execution |
| Apache Airflow | Workflow scheduling, task dependencies, retries and execution monitoring |
| dbt Core | SQL transformations, analytical models, tests, documentation and lineage |
| Soda Core | Source-oriented data quality validation |
| dbt Tests | Analytical model and transformation validation |
| PostgreSQL Extensions | Workload monitoring, text search and similarity search |
| Metabase | Interactive Pharmaceutical Intelligence Portal |
| Power BI | Advanced Data Quality reporting and executive scorecards |
| SQLFluff | SQL linting and formatting |
| pytest | Python ETL and utility testing |
| GitHub Actions | Automated development and validation workflows |
| Docker Compose | Reproducible local development services |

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

## 5.6 Pharmacy Operations Data Foundation

| Table | Purpose |
|---|---|
| `suppliers` | Supplier records |
| `stock_lots` | Inventory lot records |
| `inventory_movements` | Inventory movement records |
| `sales` | Sales transaction records |
| `sale_items` | Individual items associated with sales |

The five operational tables form an unused database foundation. They are not currently part of the main public pharmaceutical data analysis.

They contain no real-world pharmacy sales, supplier, or inventory transactions in the current database snapshot.

Synthetic operational data may be introduced later for clearly separated technical demonstrations.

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

## 6.4 Operational Tables

| Table | Records |
|---|---:|
| `suppliers` | 0 |
| `stock_lots` | 0 |
| `inventory_movements` | 0 |
| `sales` | 0 |
| `sale_items` | 0 |
| **Subtotal** | **0** |

## 6.5 Expanded Database Summary

| Metric | Result |
|---|---:|
| Total database tables | 21 |
| Populated tables | 16 |
| Empty operational tables | 5 |
| Original seven-table population | 912,754 |
| RxNorm records | 7,104,736 |
| RxClass records | 23,004 |
| **Total recorded database rows** | **8,040,494** |

These figures represent a development snapshot, not a continuously refreshed live service.

The total is a count of stored rows across tables with different data grains. It must not be interpreted as a count of unique pharmaceutical products, drugs, ingredients, or clinical entities.

Counts may change after source updates, new ETL executions, or approved integration changes.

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

The existence of integrated PostgreSQL tables does not automatically imply that every source has a dedicated reusable ETL package or a fully orchestrated pipeline.

RxNorm and RxClass integration was controlled through the source integration notebook. A dedicated production-style `src/etl/rxnorm` or `src/etl/rxclass` package has not been established as part of the verified implementation.

An initial Apache Airflow DAG source has been implemented and statically validated. Runtime deployment and end-to-end execution remain pending.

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
| HTML Quality Dashboard | Updated |
| Final Data Quality Assessment | Updated |
| Remaining Work Assessment | Updated |
| Research Phase Handoff | Created |
| Power BI CSV Import Package | Prepared |
| Power Query M Files | Prepared |
| DAX Measures | Prepared |
| Native Power BI PBIX | Created, structurally validated, opened and visually reviewed in Power BI Desktop |
| Final Excel Quality Scorecard | Verified ? 9 worksheets; package integrity and inspected worksheet structures passed |

**Assessment Conclusion**

The Advanced Data Quality assessment achieved `PASS_WITH_LIMITATIONS`.

The results demonstrate strong performance within the evaluated data quality dimensions, while preserving transparency around source coverage, incomplete fields, identifier reconciliation, and validation boundaries.

The assessment is evidence-based and does not imply universal completeness, validity, or accuracy across every record and attribute in the expanded platform.

---

# 11. Pharmaceutical Intelligence Research

**Research execution: PLANNED — NOT STARTED**

Pharmaceutical Intelligence Research is the next major analytical workstream after Advanced Data Quality release closure and explicit phase-transition approval.

The purpose is to move beyond descriptive EDA toward reusable analytical models, domain-specific research, relational exploration, and performance-aware data products.

The existing FDA, DailyMed, NPPES, RxNorm, and RxClass integrations provide the source foundation for this future work.

The research workstream must begin with a read-only database inventory and research design, not unnecessary source re-extraction.

## 11.1 Research Domains

| ID | Research Domain | Intended Output |
|---|---|---|
| PI-01 | Product & Portfolio Intelligence | Product portfolio and Product 360° |
| PI-02 | Active Ingredient Intelligence | Ingredient and combination analysis |
| PI-03 | Strength & Formulation Intelligence | Strength, dosage form and route comparisons |
| PI-04 | Therapeutic Class Intelligence | Source-backed therapeutic classification |
| PI-05 | FDA–DailyMed Intelligence | Identifier coverage and relationship analysis |
| PI-06 | Label Content Intelligence | Label search and metadata exploration |
| PI-07 | Responsible Firm Intelligence | Firm portfolio and entity resolution |
| PI-08 | Supplier & Inventory Intelligence | Supplier and inventory analytics where supported |
| PI-09 | RxNorm Terminology Intelligence | Concept, atom and relationship analysis |
| PI-10 | RxClass Classification Intelligence | Classification coverage and source-backed membership analysis |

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

**Status: FOUNDATION PREPARED — ANALYTICAL MODEL EXECUTION PENDING**

dbt (data build tool) will be introduced as the analytical SQL transformation framework.

It will not replace the existing Python ETL pipelines.

Python will continue to extract and load data into PostgreSQL. dbt will operate after the data is available in PostgreSQL.

## 12.1 Planned dbt Architecture

Three analytical model layers are planned.

### Staging Layer

Naming convention: `stg_`

Purpose:

- Standardize field names.
- Apply controlled type conversions.
- Preserve source values.
- Document source-level data grain.
- Prepare source tables for analytical transformations.

Proposed models:

- `stg_fda_products`
- `stg_fda_packages`
- `stg_dailymed_labels`
- `stg_product_ingredients`
- `stg_nppes_providers`
- `stg_nppes_taxonomies`
- `stg_rxnorm_concepts`
- `stg_rxnorm_atoms`
- `stg_rxnorm_relationships`
- `stg_rxnorm_attributes`
- `stg_rxclass_classes`
- `stg_rxclass_memberships`
- `stg_suppliers`
- `stg_stock_lots`

The current dbt project contains 21 staging model definitions. The model names listed above describe the intended analytical organization; successful parsing does not mean that the models have been executed or validated against database data.

### Intermediate Layer

Naming convention: `int_`

Purpose:

- Build reusable joins.
- Model identifier relationships.
- Preserve relationship cardinality.
- Prepare formulation attributes.
- Build source-matching evidence.
- Support firm entity resolution.
- Model terminology and classification relationships.

Proposed models:

- `int_product_ingredient_mapping`
- `int_product_package_mapping`
- `int_fda_dailymed_matching`
- `int_product_strength_attributes`
- `int_ingredient_therapeutic_class`
- `int_rxnorm_concept_relationships`
- `int_rxnorm_ndc_mapping`
- `int_rxclass_membership_evidence`
- `int_firm_entity_candidates`
- `int_supplier_product_mapping`

### Marts Layer

Naming convention: `mart_`

Purpose:

Prepare documented analytical models for SQL research and BI tools.

Proposed models:

- `mart_product_360`
- `mart_ingredient_portfolio`
- `mart_therapeutic_class`
- `mart_formulation_strength`
- `mart_fda_dailymed_coverage`
- `mart_labeler_portfolio`
- `mart_rxnorm_terminology_coverage`
- `mart_rxclass_classification_coverage`
- `mart_supplier_inventory`
- `mart_source_exceptions`

## 12.2 dbt Capabilities

Planned capabilities:

- dbt sources.
- Staging, intermediate, and mart models.
- Generic tests.
- Custom SQL tests.
- Model and column descriptions.
- Data documentation.
- Model dependency graphs.
- dbt exposures.
- Controlled snapshots where source history supports them.

Generic tests will include:

- `unique`
- `not_null`
- `relationships`
- `accepted_values`

Custom tests will cover pharmaceutical-specific business rules, identifier relationships, model grain, source evidence, and unexpected join multiplication.

The generated dbt documentation and DAG will provide a traceable view of analytical model dependencies.

**Current foundation evidence:**

- dbt parsing: successful.
- Source definitions: 21.
- Staging model definitions: 21.
- Test definitions: 161.
- Intermediate, core, and mart SQL model implementation: pending.
- dbt build and runtime test evidence: pending.

The current project is a parse-validated engineering foundation. It does not represent completed analytical transformations or deployed data marts.

---

# 13. Apache Airflow Workflow Orchestration

**Status: DAG SOURCE IMPLEMENTED — RUNTIME DEPLOYMENT PENDING**

Apache Airflow has an implemented DAG source for quality validation and dbt orchestration. Runtime deployment and end-to-end execution remain pending. The broader source-to-analytics workflow described below is a proposed future DAG.

Its responsibility is workflow orchestration, not data transformation or quality validation.

## 13.1 Proposed Main DAG

**Proposed future DAG ID:** `pharmaceutical_intelligence_pipeline`

The currently implemented quality and dbt orchestration DAG is documented separately in Section 17:

`pharmacyos_quality_and_dbt_pipeline`

Proposed task sequence:

| Task | Responsibility | Technology |
|---|---|---|
| 01 | Validate run configuration | Airflow |
| 02 | Extract or validate FDA source snapshot | Python |
| 03 | Extract or validate DailyMed source snapshot | Python |
| 04 | Extract or validate NPPES source snapshot | Python |
| 05 | Retrieve approved reference data where required | Python / API |
| 06 | Transform source data | Python |
| 07 | Load PostgreSQL | Python / PostgreSQL |
| 08 | Execute source quality checks | Soda |
| 09 | Build analytical models | dbt |
| 10 | Validate analytical models | dbt |
| 11 | Publish run metadata | PostgreSQL |
| 12 | Confirm reporting outputs | PostgreSQL |
| 13 | Optional BI refresh | Configured BI integration |

Source extraction tasks may run in parallel where dependencies and resource constraints allow.

Already integrated source archives and tables should be reused unless a specific source update or analytical requirement justifies new extraction.

## 13.2 Airflow Responsibilities

- Workflow scheduling.
- Directed Acyclic Graph task dependencies.
- Task execution monitoring.
- Retry and failure handling.
- Run-level logging.
- Execution history.
- Controlled backfills.
- Pipeline status reporting.

## 13.3 Failure and Quality Gates

The workflow must distinguish technical failures from data-quality exceptions.

- Critical quality FAIL: stop downstream publication.
- REVIEW: preserve findings and apply a documented continuation policy.
- PASS: allow dependent tasks to continue.

Transient technical failures may use controlled retries.

Deterministic errors must be investigated rather than repeatedly retried.

The first implementation will use one functional DAG with manual development runs before any recurring schedule is introduced.

Airflow metadata storage will remain separate from the PharmacyOS pharmaceutical business database.

## 13.4 Airflow Acceptance Evidence

The implementation must include:

- Validated DAG.
- Successful task execution.
- Task logs.
- Dependency evidence.
- Retry behavior.
- Failure-handling test.
- Environment and connection documentation.

The current DAG source implementation has passed static validation:

- Static structural tests: 6/6 passed.
- Python syntax validation: passed.
- Airflow runtime deployment: pending.
- Scheduler execution and end-to-end acceptance evidence: pending.

An unexecuted DAG file is not considered a runtime-validated orchestration deployment.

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

## 15.2 Power BI — Advanced Data Quality Reporting

**Status: NATIVE PBIX CREATED, STRUCTURALLY VALIDATED, OPENED AND VISUALLY REVIEWED**

Power BI is a required portfolio deliverable for the Advanced Data Quality workstream.

The intended report will include relevant pages such as:

- Executive Quality Overview.
- Quality Dimensions.
- Findings and Limitations.
- FDA Reconciliation.
- DailyMed Reconciliation.
- Source Coverage and Consistency.
- Research-related quality reporting where appropriate.

Existing preparation includes:

- Eight CSV import tables.
- Eight Power Query M files.
- DAX measure definitions.
- Import instructions.

The native V3 `.pbix` report has been created, structurally validated, opened in Power BI Desktop, and visually reviewed. Its five report pages and 37 visual definitions were verified.

Power BI may later be extended with Pharmaceutical Intelligence reporting if it adds value beyond the Metabase exploration portal. The two tools should not duplicate the same dashboards without a clear reason.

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

## 16.3 Research Phase Entry Checklist

Pharmaceutical Intelligence Research must not begin until the preceding project phase has been formally closed and the project owner has explicitly approved the transition.

### Advanced Data Quality Closure

- Verify the final Advanced Data Quality findings register.
- Verify all outstanding review items and accepted limitations.
- Confirm Soda quality-check results and supporting evidence.
- Verify the final Excel Quality Scorecard.
- Verify the native Power BI deliverable and associated report outputs.
- Confirm the HTML dashboard and supporting quality documentation.
- Confirm that final release files are organized and reproducible.

### Source Integration Handover

- Verify the five-source `SOURCE_REGISTER.csv`.
- Review `SOURCE_INVENTORY.md`.
- Review `DATA_PROVENANCE.md`.
- Review `INTEGRATION_PLAN.md`.
- Confirm that documented source limitations are carried into Research model definitions.
- Confirm that existing RxNorm and RxClass table coverage is understood.
- Identify source updates that may be necessary for the proposed research questions.

### Database Readiness

The initial Research activity must be a read-only PostgreSQL inventory.

It must inspect:

- Schemas and tables.
- Columns and data types.
- Primary and foreign keys.
- Indexes.
- Table row counts.
- Existing relationships.
- Source data grain.
- Existing quality constraints.
- Database permissions.
- Current analytical and operational boundaries.

The initial inventory must not modify existing source tables or validated database structures.

### Development Environment Readiness

Before implementation:

- Verify Python and package versions.
- Verify PostgreSQL connectivity.
- Select compatible dbt Core and PostgreSQL adapter versions.
- Define a dedicated dbt development target.
- Review Docker and Docker Compose requirements.
- Select a compatible Apache Airflow environment.
- Define Metabase read-only database access.
- Define configuration and secret-management procedures.
- Confirm Git and automated testing conventions.

### Explicit Phase Authorization

The transition requires:

1. Advanced Data Quality closure.
2. Verification of release deliverables.
3. Review of the Research entry checklist.
4. Communication of the proposed next phase.
5. Explicit approval from the project owner.

Until these conditions are satisfied, the status must remain:

**PLANNED — NOT STARTED**

The existing parse-validated dbt project foundation and statically validated Airflow DAG source may be maintained as engineering preparation.

Before explicit phase authorization, no analytical model build, production workflow deployment, analytical mart implementation, or Pharmaceutical Intelligence Research execution may begin.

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

PharmacyOS includes an Apache Airflow orchestration layer designed to coordinate pharmaceutical data quality validation and dbt transformations.

### Implemented DAG

**DAG ID:** `pharmacyos_quality_and_dbt_pipeline`

The DAG defines eight tasks:

1. Runtime preflight
2. Soda source quality validation
3. Great Expectations source quality validation
4. dbt staging build and tests
5. dbt intermediate build and tests
6. Great Expectations PostgreSQL batch validation
7. dbt core build and tests
8. dbt marts build and tests

Soda and Great Expectations source validation are configured to run in parallel. Subsequent transformation stages are dependency-controlled.

### Reliability and Execution Design

- Configurable external commands through environment variables.
- Safe subprocess execution with `shell=False`.
- Command execution timeout.
- Airflow task execution timeout.
- Retry policy with exponential backoff.
- Centralized task failure handling.
- Single active DAG run.
- Manual triggering with catchup disabled.

### Validation Status

- DAG source implementation: Completed
- Static structural tests: 6/6 passed
- Python syntax validation: Passed
- Airflow runtime deployment: Pending
- Scheduler execution and end-to-end validation: Pending

The orchestration implementation is part of the PharmacyOS engineering architecture. Full runtime validation is reserved for a compatible Linux or container-based Airflow environment.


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

## 18.3 Planned Technology Additions

| Technology | Purpose | Priority |
|---|---|---|
| dbt Core | Analytics engineering and SQL transformations | High — parse-validated foundation; model execution pending |
| dbt-postgres | PostgreSQL adapter | High — installed in isolated dbt environment |
| Apache Airflow | Workflow orchestration | High — DAG source implemented; runtime deployment pending |
| Metabase | Pharmaceutical Intelligence Portal | High |
| pg_stat_statements | PostgreSQL workload monitoring | High |
| pg_trgm | Similarity search and entity resolution | Medium |
| PostgreSQL Full-Text Search | DailyMed label search | High |
| SQLFluff | SQL linting | Medium |
| GitHub Actions | CI validation | Medium |
| Docker Compose | Reproducible development environment | Medium |
| Power BI Desktop | Native quality reporting `.pbix` | Required release deliverable |

Tool inclusion in these tables does not imply completed implementation.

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

The dbt environment has already been prepared separately from the main Python 3.14 environment.

- Dedicated environment: `implementation/.venv-dbt`
- Python version: 3.12.16
- dbt Core: 1.11.17
- dbt-postgres: 1.11.0
- dbt parsing: successful
- Analytical model execution and runtime validation: pending

For environment reproduction, the adapter can be installed in a compatible isolated environment using:

```bash
python -m pip install dbt-postgres
```

The dbt profile will normally be stored outside the project repository:

```text
%USERPROFILE%\.dbt\profiles.yml
```

Database credentials will be supplied through environment variables or approved secret configuration.

## 20.4 Future Airflow Configuration

Apache Airflow will use a version-compatible installation and the official installation constraints.

A dedicated development environment and metadata database will be maintained separately from the PharmacyOS business database.

A Docker Compose development deployment will be evaluated for local workflow demonstration. The DAG source already exists, but a compatible Airflow runtime deployment and end-to-end validation remain pending.

No Airflow, dbt, or Docker service will be installed into the existing project environment without first verifying dependency compatibility.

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
- [x] Completeness scoring.
- [x] Uniqueness scoring.
- [x] Validity scoring.
- [x] Consistency scoring.
- [x] FDA reconciliation assessment.
- [x] DailyMed reconciliation assessment.
- [x] NPPES controls.
- [x] Soda final execution: 7 / 7 PASS.
- [x] Quality dimensions: 4 / 4 verified.
- [x] HTML quality dashboard updated.
- [x] Final quality assessment and remaining work documentation.
- [x] Research phase handoff note created.
- [x] Power BI import preparation package.
- [x] Verify final Excel scorecard ? 9 worksheets; package integrity and inspected worksheet structures passed.
- [x] Create, structurally validate, open, and visually review native Power BI `.pbix`.
- [ ] Complete final portfolio release review.

**Assessment:** `PASS_WITH_LIMITATIONS` — 12 PASS, 3 REVIEW, 0 FAIL.

The assessment results are established, but the release is not considered fully closed until the remaining required deliverables are verified.

## Phase 5 — Pharmaceutical Intelligence Research

**Engineering foundation status:** IN PROGRESS.

The dbt project foundation and Airflow DAG source implementation have been prepared and subjected to initial validation. These engineering activities do not constitute completion or authorization of Pharmaceutical Intelligence Research.

Current implementation evidence:
- dbt project parsing: successful.
- dbt source definitions: 21.
- dbt staging model definitions: 21.
- dbt test definitions: 161.
- Executed dbt test run (2026-12-17): 25/25 test results PASS, with zero failures.
- The recorded run contains test results only; it does not prove model materialization or a successful model build.
- Airflow DAG structural tests: 6/6 passed.
- Airflow runtime deployment and end-to-end execution: pending.

Research execution remains subject to the formal phase-entry approval and outstanding release requirements.

**Research execution: PLANNED — NOT STARTED**

- [ ] Read-only PostgreSQL schema and source inventory.
- [ ] Analytical grain and relationship documentation.
- [ ] Pharmaceutical research question catalogue.
- [x] dbt project foundation prepared and parse-validated; analytical execution pending.
- [ ] dbt staging models.
- [ ] dbt intermediate models.
- [ ] dbt analytical marts.
- [ ] dbt generic and custom tests.
- [ ] dbt documentation and lineage.
- [ ] RxNorm terminology research using existing integrated tables.
- [ ] RxClass classification research using existing integrated tables.
- [ ] Additional membership extraction assessment, if justified.
- [ ] Product 360° analytics.
- [ ] Ingredient and combination product intelligence.
- [ ] Strength and formulation intelligence.
- [ ] Therapeutic class analysis.
- [ ] FDA–DailyMed identifier intelligence.
- [ ] Responsible firm portfolio analysis.
- [ ] Supplier and inventory analytics where supported.
- [ ] PostgreSQL query performance lab.
- [ ] Full-text and similarity search.
- [ ] Metabase Intelligence Portal.
- [ ] Research findings and technical reports.

**Planned outputs:** Reproducible SQL, dbt models, test evidence, interactive dashboards, execution plans, performance benchmarks, source reconciliation reports, and research findings.

Research execution must not begin until the preceding phase has been closed, the phase transition has been communicated, and explicit approval has been received.

## Phase 6 — Final Portfolio Release

- [ ] Verify ETL modules and pipeline execution.
- [ ] Complete automated tests.
- [ ] Complete EDA verification.
- [ ] Finalize Advanced Data Quality deliverables.
- [ ] Validate native Power BI report.
- [ ] Finalize Pharmaceutical Intelligence Research.
- [ ] Validate dbt and Airflow execution evidence.
- [ ] Validate PostgreSQL performance experiments.
- [ ] Finalize Metabase dashboards.
- [ ] Finalize technical reports and data dictionary.
- [ ] Finalize data lineage documentation.
- [ ] Review repository structure.
- [ ] Verify dependency and environment documentation.
- [ ] Review `.env.example` and `.gitignore`.
- [ ] Prepare GitHub portfolio presentation.

**Expected outcome:** A reproducible, documented, technically validated pharmaceutical data engineering and intelligence platform.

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

The current pharmaceutical and provider datasets originate from US public information systems.

Future international integrations will require region-specific identifiers, additional data sources, and country-specific validation.

The project does not currently contain real pharmacy purchasing, supplier delivery, sales, or inventory transaction data.

Synthetic operational records, when used, will be labeled and separated from public-source datasets.

All findings must be interpreted according to their source definitions, coverage, update frequency, and limitations.

The existence of a source identifier match does not automatically prove clinical equivalence, legal manufacturer identity, commercial activity, or current market availability.

---

# 23. Professional Portfolio Positioning

PharmacyOS is designed to demonstrate transferable technical capabilities across several data-related career paths.

| Target Role | Demonstrated Project Capabilities |
|---|---|
| Data Engineer | Python ETL, PostgreSQL, source integration and future Airflow orchestration |
| Analytics Engineer | Planned dbt models, SQL transformations, tests and lineage |
| Data Analyst | SQL research, analytical questions, findings and visualization |
| BI Developer | Metabase, Power BI, metric design and dashboards |
| Database / SQL Analyst | Query plans, indexing and performance optimization |
| Data Quality Analyst | Soda, validation, reconciliation and quality reporting |
| Healthcare Data Analyst | Pharmaceutical and healthcare data interpretation |
| Pharmaceutical Data Analyst | Drug terminology, product relationships and classification evidence |
| Supply Chain Analyst | Supplier, inventory and operational data analysis where supported |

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

The five-source integration foundation is established. The immediate priority is to complete the remaining Advanced Data Quality release deliverables without prematurely starting the Research workstream.

The final objective is to demonstrate the ability to design, build, validate, operate, and communicate a complete analytical data platform.

---

**PharmacyOS — Pharmaceutical Data Engineering & Intelligence Platform**

*Integrating pharmaceutical domain knowledge with data engineering, analytics engineering, database performance, and business intelligence.*
