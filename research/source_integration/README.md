# PharmacyOS — Data Source Integration & Expansion

**Project:** PharmacyOS — Pharmaceutical Data Engineering & Intelligence Platform
**Workstream:** Data Source Integration & Expansion
**Directory:** `research/source_integration/`
**Status:** IMPLEMENTATION AND SOURCE-TO-DATABASE VERIFICATION COMPLETED
**Documentation status:** Final README update and closure verification pending
**Last updated:** 16 December 2026

---

## 1. Overview

The Data Source Integration & Expansion workstream establishes a controlled, reproducible, and traceable foundation for pharmaceutical and healthcare data within PharmacyOS.

The workstream evaluates authoritative public data sources, inventories existing integrations, assesses source formats and metadata, implements controlled extraction and transformation workflows, integrates approved datasets into PostgreSQL, and verifies source-to-database consistency.

The completed integration scope covers five public data sources:

1. FDA openFDA — National Drug Code Directory
2. DailyMed — Structured Product Label information
3. CMS NPPES — National Plan and Provider Enumeration System
4. NLM RxNorm — Standardized drug terminology
5. NLM RxClass — Drug classification and class relationships

The workstream combines source archive inspection, API assessment, Python-based processing, identifier normalization, relational database integration, reconciliation, and technical documentation.

**Current position:** All five source integrations have implementation evidence and documented scope. Independent database verification has been completed for the RxNorm and RxClass integrations. Source-specific limitations and outstanding decisions remain explicitly documented.

This workstream does not imply that every available record from every source has been integrated. Coverage is defined by the actual implemented ETL scope and verified source-to-database results.

---

## 2. Objectives

The workstream addresses the following objectives:

- Inventory existing pharmaceutical and healthcare data integrations.
- Evaluate authoritative additional reference sources.
- Inspect source archives, API endpoints, file formats, schemas, and metadata.
- Identify existing ETL implementations and PostgreSQL destination tables.
- Preserve source identifiers and original source evidence.
- Define source-to-database mappings.
- Implement controlled extraction, transformation, and loading processes.
- Normalize identifiers only where source specifications support the transformation.
- Verify database records against their corresponding source data.
- Record source versions, archive metadata, hashes, and known limitations.
- Establish reproducible integration and documentation procedures.
- Prevent unsupported product, ingredient, provider, or classification relationships.
- Avoid duplicating existing ETL logic or modifying validated data without an approved procedure.

---

## 3. Integrated Data Sources

### 3.1 FDA openFDA — National Drug Code Directory

**Provider:** U.S. Food and Drug Administration
**Official source:** https://open.fda.gov/apis/drug/ndc/
**Local archive:** `data/raw/fda/drug-ndc-0001-of-0001.json.zip`
**Source update metadata:** 11 December 2026

**Purpose**

The FDA NDC source provides pharmaceutical product listing, product identifiers, labeler information, dosage forms, routes, marketing information, and package-level identifiers.

**Integrated information**

- Product NDC identifiers.
- Brand and generic product names.
- Labeler information.
- Dosage forms.
- Routes of administration.
- Marketing categories and application information.
- Product listing and marketing dates.
- Product ingredients.
- Package NDC identifiers and package relationships.

**Verified source assessment**

| Metric | Verified result |
|---|---:|
| Source result occurrences | 138,921 |
| Unique product NDCs | 136,485 |
| Duplicate excess product occurrences | 2,436 |
| Package occurrences | 257,252 |
| Unique package NDCs | 257,248 |
| Duplicate excess package occurrences | 4 |
| PostgreSQL product records | 136,485 |
| PostgreSQL package records | 257,248 |
| Product key coverage | 100% |
| Package key coverage | 100% |

**Archive metadata**

- Archive size: 28,161,109 bytes.
- SHA-256: `8c29dc2fb576b08f17412981159757736c46dcd72f96463d6bf0614d0f0ee922`
- Uncompressed JSON member size: 246,856,096 bytes.

**Transformation and integration**

Product records are transformed into the existing PostgreSQL product model. Ingredient and package information are expanded into their corresponding relational tables.

The integration preserves product-level and package-level entity distinctions.

**Known limitation and pending technical decision**

Four duplicate package NDC groups contain differing `marketing_start_date` values.

The current transformation uses `drop_duplicates(subset=["package_ndc"])`, which retains the first occurrence. The existing database therefore reflects the first source variants.

The correct date-selection policy has not been established. No automatic replacement or arbitrary date-selection rule should be introduced until the source semantics are evaluated.

**Interpretation boundary**

FDA NDC listing does not independently establish FDA approval, commercial sales, clinical utilization, or market share.

---

### 3.2 DailyMed — Structured Product Label Information

**Provider:** U.S. National Library of Medicine
**Official source:** https://dailymed.nlm.nih.gov/dailymed/app-support-web-services.cfm
**Local archive:** `data/raw/dailymed/dm_spl_daily_update_12112026.zip`

**Purpose**

DailyMed provides structured pharmaceutical labeling information and relationships between SPL documents and associated products.

**Integrated information**

- SPL label records.
- SPL set identifiers.
- Label metadata.
- Product relationships.
- NDC associations.
- Ingredient information.
- Product and label category information.

**Verified archive assessment**

| Metric | Verified result |
|---|---:|
| Archive size | 116,791,688 bytes |
| Archive SHA-256 | `94bb3b1fd9f2bc9bbbad17bdc5254de3c807b75ad5d4f9139e9c927bca50d519` |
| Outer archive members | 353 |
| Nested ZIP archives | 350 |
| Valid nested ZIP archives | 350 |
| Parsed XML files | 350 |
| XML parsing errors | 0 |
| SPL set identifiers | 350 |

**Source category distribution**

| Category | Source documents |
|---|---:|
| Animal | 4 |
| Homeopathic | 41 |
| OTC | 145 |
| Other | 2 |
| Prescription | 158 |
| **Total** | **350** |

**PostgreSQL integration**

| Destination | Verified records |
|---|---:|
| `dailymed_labels` | 303 |
| `dailymed_label_products` | 426 |
| DailyMed ingredient records in shared `drug_ingredients` | 218,460 |

**Reconciliation**

- All 303 database label identifiers were found in the source archive.
- The 303 integrated labels comprise 145 OTC and 158 prescription records.
- 47 source documents were not included in the configured ETL scope.
- The excluded documents comprise 4 animal, 41 homeopathic, and 2 other-category documents.

**Scope boundary**

The current ETL configuration includes:

`TARGET_CATEGORIES = {"prescription", "otc"}`

Therefore, the reconciliation result represents complete identifier reconciliation within the configured prescription and OTC integration scope. It must not be described as complete integration of all 350 source documents.

---

### 3.3 CMS NPPES — National Plan and Provider Enumeration System

**Provider:** Centers for Medicare & Medicaid Services
**Official source:** https://npiregistry.cms.hhs.gov/registry/help-api
**Local archive:** `data/raw/nppes/NPPES_Data_Dissemination_November_2026_V2.zip`

**Purpose**

NPPES provides public National Provider Identifier information and associated provider taxonomy classifications.

**Integrated scope**

The current PharmacyOS integration focuses on pharmacy organizations rather than the entire NPPES provider population.

The implementation uses:

- Organization entity type.
- Valid ten-digit NPI identifiers.
- A configured allowlist of 12 pharmacy taxonomy codes.
- Provider taxonomy relationships.
- Primary taxonomy indicators.
- Duplicate taxonomy-row handling.

**Verified archive assessment**

| Metric | Verified result |
|---|---:|
| Archive size | 1,130,479,129 bytes |
| Archive SHA-256 | `c5a34fba9b2e04bcb87358a1e3f9f4bbfc79b49b71fb37b71f9de43570c18713` |
| ZIP integrity | PASS |
| Archive members | 10 |
| Main NPPES CSV columns | 330 |
| Main NPPES CSV records | 9,891,116 |

**Filtered integration results**

| Metric | Verified result |
|---|---:|
| Organization entity records | 1,990,237 |
| Valid organization NPIs | 1,990,237 |
| Qualifying pharmacy taxonomy rows | 112,753 |
| Expected unique pharmacy providers | 112,753 |
| Expected unique provider-taxonomy pairs | 187,237 |
| PostgreSQL providers | 112,753 |
| PostgreSQL taxonomy pairs | 187,237 |

**Source-to-database reconciliation**

| Check | Result |
|---|---:|
| Source-only NPIs | 0 |
| Database-only NPIs | 0 |
| Missing taxonomy pairs | 0 |
| Extra taxonomy pairs | 0 |
| Primary-flag mismatches | 0 |
| Overall reconciliation | PASS |

**Primary taxonomy observations**

- 110,450 providers have a primary pharmacy taxonomy in the source.
- 2,303 providers use the configured fallback behavior.

The verified comparison concerns taxonomy association flags. It does not establish a separate provider-level primary taxonomy code field unless that field is independently confirmed in the database model.

**Scope limitations**

The current ETL integrates the `npidata` main dataset and the configured pharmacy organization subset.

The following archive components are not included in the current integration:

- Endpoint records.
- Practice location records (`pl`).
- Other name records (`othername`).

The local November 2026 release also predates the newer December 2026 release listing. A subsequent release assessment is required before treating this archive as the latest available source snapshot.

NPI registration must not be interpreted as proof of current professional licensure or active practice.

---

### 3.4 NLM RxNorm — Standardized Drug Terminology

**Provider:** U.S. National Library of Medicine
**Official source:** https://www.nlm.nih.gov/research/umls/rxnorm/
**Local archive:** `data/raw/rxnorm/RxNorm_full_prescribe_12072026.zip`
**Release:** 7 December 2026 — Current Prescribable Content

**Official archive URL:**

https://download.nlm.nih.gov/rxnorm/RxNorm_full_prescribe_12072026.zip

**Purpose**

RxNorm provides standardized clinical drug terminology and identifiers that support consistent medication concept identification and relationships across pharmaceutical information systems.

**Integrated information**

- RxNorm concepts.
- RxNorm atoms.
- Concept relationships.
- Concept attributes.
- NDC associations.
- FDA package crosswalk information.

**Archive metadata**

| Attribute | Verified value |
|---|---|
| Archive size | 75,153,777 bytes |
| MD5 | `39d54c59bc981c02b063b8f053d0bcc4` |
| SHA-256 | `aed29ece757239fb5fab943ae4ac779576b781c13631b497ad0f370885389487` |
| ZIP integrity | PASS |
| Archive members | 16 |
| Release type | Current Prescribable Content |

This release should not be described as the complete UMLS distribution.

**Source profiling**

| Source component | Records |
|---|---:|
| RXNCONSO | 248,232 |
| RXNREL | 2,600,682 |
| RXNSAT | 3,391,518 |

The source components were profiled for malformed records, blank core fields, encoding problems, and duplicate keys.

**PostgreSQL integration**

Six tables were created and independently verified:

| Table | Verified records |
|---|---:|
| `rxnorm_concepts` | 83,087 |
| `rxnorm_atoms` | 248,232 |
| `rxnorm_relationships` | 2,600,682 |
| `rxnorm_attributes` | 3,391,518 |
| `rxnorm_ndc_crosswalk` | 444,348 |
| `rxnorm_fda_package_crosswalk` | 336,580 |

**NDC crosswalk assessment**

The integration uses source-provided RxNorm NDC and MTHSPL NDC assertions, together with supported NDC normalization rules.

| Metric | Verified result |
|---|---:|
| Unique RXNORM NDC values | 240,242 |
| MTHSPL NDC attribute rows | 204,106 |
| Initial FDA/RxNorm distinct NDC overlap | 164,077 |
| Additional distinct MTHSPL matches | 888 |
| Combined distinct normalized FDA NDC matches | 164,965 |
| Remaining FDA normalized NDCs without a match | 92,281 |
| Distinct RxCUI values represented in crosswalk | 13,362 |

Independent validation confirmed:

- 336,580 crosswalk rows.
- 164,965 distinct normalized FDA NDCs.
- 164,965 distinct RxNorm normalized NDCs.
- 164,965 distinct FDA package identifiers.
- Zero null FDA normalized NDC values.
- All 336,580 rows classified as `DIRECT_SOURCE_NDC_ASSERTION`.

**Interpretation boundary**

The 164,965 figure represents distinct normalized FDA NDC identifiers supported by direct source NDC assertions.

It must not be interpreted as 164,965 independently validated clinical drug-product mappings.

The crosswalk preserves source-level identifier evidence. Unverified name-based candidate matches have not been persisted as confirmed relationships.

**Implementation note**

The integration was controlled through the source discovery notebook. A dedicated reusable `src/etl/rxnorm` module has not been established.

---

### 3.5 NLM RxClass — Drug Classification and Class Relationships

**Provider:** U.S. National Library of Medicine
**API base:** https://rxnav.nlm.nih.gov/REST/rxclass

**Purpose**

RxClass provides drug classification information and relationships between drug concepts and classification systems.

It supports future pharmaceutical intelligence analysis involving therapeutic, pharmacological, chemical, and other classification structures.

**Assessed classification types**

The API assessment covered 13 classification types, including:

- ATC1–ATC4.
- CHEM.
- CVX.
- DISEASE.
- DISPOS.
- EPC.
- MOA.
- PE.
- PK.
- SCHEDULE.
- STRUCT.
- TC.
- VA.

**Class catalogue integration**

| Classification type | Records |
|---|---:|
| ATC1–ATC4 | 1,319 |
| CHEM | 10,364 |
| CVX | 233 |
| DISEASE | 5,993 |
| DISPOS | 342 |
| EPC | 762 |
| MOA | 791 |
| PE | 1,873 |
| PK | 59 |
| SCHEDULE | 6 |
| STRUCT | 283 |
| TC | 66 |
| VA | 576 |
| **Total** | **22,667** |

**Source-version catalogue**

Ten relationship sources were assessed:

- ATC
- ATCPROD
- CDC
- DAILYMED
- FDASPL
- FMTSME
- MEDRT
- RXNORM
- SNOMEDCT
- VA

Source-version information was persisted where available. Missing version values must remain missing rather than being inferred.

**PostgreSQL integration**

Three tables were created and independently verified:

| Table | Verified records |
|---|---:|
| `rxclass_classes` | 22,667 |
| `rxclass_source_versions` | 10 |
| `rxclass_memberships` | 327 |

**Drug-class membership verification**

The membership API integration used five sampled RxCUIs from the 13,362 distinct RxCUIs represented in the FDA/RxNorm crosswalk.

| Sampled RxCUI | Membership records |
|---|---:|
| 1000000 | 98 |
| 1738495 | 36 |
| 2572292 | 38 |
| 477130 | 57 |
| 999996 | 98 |
| **Total** | **327** |

Independent validation confirmed:

- 327 membership records.
- Five sampled query RxCUIs.
- 16 distinct returned member RxCUIs.
- 102 distinct classes represented.
- Seven relationship sources represented.
- Zero memberships outside the requested sample scope.
- Zero membership records without a matching class catalogue entry.
- Zero duplicate natural membership keys.

**Important coverage limitation**

The 22,667 classification catalogue records represent the assessed class catalogue integration.

The 327 membership records represent a five-RxCUI sample, not a complete membership extraction for all 13,362 crosswalk RxCUIs.

Returned member RxCUIs may differ from the query RxCUI because RxClass can return related drug concepts. The query concept and returned member concept must therefore remain separate fields in the data model.

**Implementation note**

The integration was controlled through the source discovery notebook. A dedicated reusable `src/etl/rxclass` module has not been established.

---

## 4. PostgreSQL Integration Summary

The workstream integrates source data into the existing PharmacyOS PostgreSQL environment.

The verified integration includes:

- FDA product and package records.
- DailyMed labels, product relationships, and ingredient information.
- NPPES pharmacy organization records and taxonomy relationships.
- RxNorm concepts, atoms, relationships, attributes, and NDC crosswalks.
- RxClass classification catalogue, source versions, and sampled memberships.

### 4.1 Verified New RxNorm and RxClass Tables

The following nine tables were created and independently verified:

**RxNorm**

1. `rxnorm_concepts`
2. `rxnorm_atoms`
3. `rxnorm_relationships`
4. `rxnorm_attributes`
5. `rxnorm_ndc_crosswalk`
6. `rxnorm_fda_package_crosswalk`

**RxClass**

7. `rxclass_classes`
8. `rxclass_source_versions`
9. `rxclass_memberships`

These are additions to the existing PharmacyOS relational model.

Table counts in this document refer to the verified integration outputs described in the source-specific sections. They should not be interpreted as a claim that all source datasets or all possible source relationships have been loaded.

### 4.2 Integration Principles

The following principles govern the source integration model:

- Preserve source identifiers.
- Preserve product, package, ingredient, label, provider, and classification entity distinctions.
- Maintain source-level relationship evidence.
- Keep query identifiers separate from returned related concept identifiers.
- Preserve source version information where available.
- Avoid unsupported entity matching.
- Reconcile source and database records using explicit keys.
- Keep analytical assumptions separate from source facts.

---

## 5. Source-to-Database Verification

The workstream used different verification strategies according to the source structure.

| Source | Verification approach | Verified outcome |
|---|---|---|
| FDA | Product and package NDC key reconciliation | PASS |
| DailyMed | SPL setId reconciliation within configured categories | PASS |
| CMS NPPES | Pharmacy provider and taxonomy-pair reconciliation | PASS |
| RxNorm | Independent table verification and NDC crosswalk validation | PASS |
| RxClass | Independent catalogue, source-version, and sampled-membership verification | PASS |

A PASS result applies to the stated verification scope. It does not imply universal coverage of all records available from the source provider.

### 5.1 Reconciliation Rules

- Source-only and database-only identifiers must be reported.
- Missing and extra relationship records must be identified.
- Duplicate natural keys must be assessed.
- Primary indicators must be compared where the data model supports that comparison.
- Source-level candidate relationships must not be promoted to confirmed matches without evidence.
- Scope exclusions must be documented separately from technical failures.

---

## 6. Source Inventory and Documentation Files

The following files form the authoritative documentation set for this workstream.

| File | Purpose |
|---|---|
| `README.md` | Workstream scope, integrated sources, architecture, verification results, and limitations. |
| `SOURCE_REGISTER.csv` | Central structured register of source metadata, archive information, implementation status, and coverage. |
| `SOURCE_INVENTORY.md` | Detailed inventory of source files, ETL implementations, database tables, and source coverage. |
| `DATA_PROVENANCE.md` | Source origin, release metadata, archive hashes, transformation lineage, and destination traceability. |
| `INTEGRATION_PLAN.md` | Integration architecture, technical decisions, verification requirements, and outstanding work. |
| `01_source_discovery_and_metadata.ipynb` | Reproducible source discovery, archive inspection, profiling, API assessment, integration, and validation workflow. |

These documents must remain consistent with the verified project state.

The structured source register is the central source-status reference. The detailed Markdown documents provide the technical explanations and evidence.

---

## 7. Data Provenance Requirements

For each source, the available provenance information must be retained.

Required or recommended metadata includes:

- Source name and provider.
- Official endpoint or download location.
- Dataset and release identifier.
- Published source date or release version.
- Local extraction timestamp, where recorded.
- Original archive or file name.
- Original file format.
- Archive size.
- Cryptographic checksum.
- Source record counts.
- Transformation logic.
- Destination database tables.
- Reconciliation results.
- Known limitations.
- Outstanding technical decisions.

Published source dates and local extraction timestamps must remain distinct.

A checksum identifies the exact local archive content; it does not independently establish the authenticity of the source publisher.

Unknown or unrecorded metadata must not be invented.

---

## 8. Technical Environment and Implementation Approach

The integration workstream uses the existing PharmacyOS environment:

- Python
- Jupyter Notebook
- PostgreSQL 17
- Pandas
- SQLAlchemy
- Psycopg
- ijson
- Requests
- Git

Jupyter Notebook is used for source inspection, profiling, controlled API assessment, integration validation, and reproducible technical analysis.

Existing source ETL implementations are reused where available.

RxNorm and RxClass integrations were controlled through the source discovery notebook. Dedicated reusable ETL modules for these two sources have not yet been established.

A future refactoring decision should consider whether the source-specific processing logic should be promoted into reusable Python modules. Such refactoring must preserve the already verified database results and source evidence.

---

## 9. Known Limitations and Outstanding Decisions

The following limitations remain relevant to future development.

| Source | Limitation or outstanding decision |
|---|---|
| FDA | Four duplicate package NDC groups have conflicting `marketing_start_date` values. Deduplication policy requires source-semantic review. |
| DailyMed | Animal, homeopathic, and other-category documents are outside the configured prescription/OTC ETL scope. |
| CMS NPPES | Current integration covers the pharmacy organization subset, not the complete NPPES population. |
| CMS NPPES | Endpoint, practice-location, and other-name datasets are not integrated. |
| CMS NPPES | The local November 2026 release predates the newer December 2026 release listing. |
| RxNorm | Crosswalk coverage represents direct source NDC assertions, not universal clinical product equivalence. |
| RxNorm | Unverified name-based candidate matches have not been persisted as confirmed mappings. |
| RxClass | Membership extraction covers five sampled RxCUIs, not all RxCUI values represented in the crosswalk. |
| RxNorm / RxClass | Dedicated reusable source ETL modules have not yet been established. |

These limitations do not invalidate the completed integration checks. They define the boundaries of the verified implementation.

---

## 10. Integration Governance

All future source integration work must follow these rules:

1. Do not overwrite validated source data without an approved migration or replacement procedure.
2. Preserve original source identifiers and source-level values.
3. Do not infer missing pharmaceutical relationships.
4. Do not interpret candidate matches as confirmed matches.
5. Record source versions and archive hashes where available.
6. Maintain clear distinctions between source facts and derived attributes.
7. Preserve the grain of products, packages, ingredients, labels, providers, and classifications.
8. Reconcile source and destination records after every material integration change.
9. Keep API and archive access within the applicable provider terms.
10. Document all scope exclusions and unresolved issues.
11. Avoid unnecessary duplicate ETL implementations.
12. Do not modify unrelated validated database tables as part of source documentation work.

---

## 11. Workstream Deliverables and Completion

The workstream produced the following verified deliverables:

- Five-source structured source register.
- FDA archive and database reconciliation evidence.
- DailyMed archive, XML, and scoped database reconciliation evidence.
- CMS NPPES archive, schema, and pharmacy organization reconciliation evidence.
- RxNorm archive profiling and six-table PostgreSQL integration.
- RxNorm NDC crosswalk validation.
- RxClass API assessment and class catalogue integration.
- RxClass sampled membership integration and independent verification.
- Source inventory documentation.
- Data provenance documentation.
- Technical integration plan.
- Reproducible source discovery notebook.

### Completion assessment

The implementation and source-to-database verification activities for all five sources have been completed within their explicitly documented scopes.

The remaining limitations are recorded rather than concealed or treated as completed functionality.

Final documentation consistency and repository-level closure verification remain the last administrative steps for this workstream.

---

## 12. Relationship to the Next Project Phase

**Next workstream:** Pharmaceutical Intelligence Research
**Status:** PLANNED — NOT STARTED

Data Source Integration & Expansion provides the source foundation for future pharmaceutical intelligence work.

It does not authorize the start of the Research workstream.

The next phase remains subject to:

- Advanced Data Quality closure.
- Verification of outstanding release deliverables.
- Review of the existing PostgreSQL schema and data-quality boundaries.
- Communication of the proposed phase transition.
- Explicit approval from the project owner.

No Research workflow, dbt analytical model implementation, Airflow orchestration implementation, or pharmaceutical intelligence analysis should be treated as started solely because the source integrations are complete.

---

**PharmacyOS — Pharmaceutical Data Engineering & Intelligence Platform**

*Controlled pharmaceutical data integration, source provenance, relational integrity, and evidence-based source reconciliation.*