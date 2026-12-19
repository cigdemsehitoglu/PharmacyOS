# PharmacyOS — Existing Source & ETL Inventory

**Workstream:** Data Source Integration & Expansion
**Project:** PharmacyOS — Pharmaceutical Data Engineering & Intelligence Platform
**Inventory date:** December 15, 2026
**Status:** Initial file-level discovery completed; database inventory pending.

## 1. Inventory Scope

This inventory documents the source archives, Python ETL modules, and supporting source-management files identified during the initial read-only inspection.

Scanned project locations:

- `data/raw/`
- `data/processed/`
- `data/interim/`
- `data/external/`
- `src/etl/`
- `config/`

File presence and filesystem sizes were identified from the local project environment. ZIP archive integrity, SHA-256 checksums, source release metadata, and complete record counts have not yet been independently verified.

## 2. Existing Raw Source Archives

| Source | Local file | Relative path | Size (bytes) | Size (MiB) |
|---|---|---|---:|---:|
| FDA NDC | `drug-ndc-0001-of-0001.json.zip` | `data/raw/fda/` | 28,161,109 | 26.857 |
| DailyMed SPL | `dm_spl_daily_update_12112026.zip` | `data/raw/dailymed/` | 116,791,688 | 111.381 |
| CMS NPPES | `NPPES_Data_Dissemination_November_2026_V2.zip` | `data/raw/nppes/` | 1,130,479,129 | 1,078.109 |

**Interpretation:** All three listed archives were found in the local raw-data directory. Their presence does not, by itself, establish successful archive integrity verification or confirm the complete source release contents.
### 2.1 FDA Archive Verification

The local FDA NDC archive was inspected and its ZIP integrity was successfully verified.

| Metadata | Verified value |
|---|---|
| Provider | U.S. Food and Drug Administration (FDA) |
| Dataset | National Drug Code (NDC) Directory |
| Archive filename | `drug-ndc-0001-of-0001.json.zip` |
| Relative path | `data/raw/fda/drug-ndc-0001-of-0001.json.zip` |
| File size | 28,161,109 bytes |
| File size | 26.857 MiB |
| ZIP entries | 1 |
| Internal JSON filename | `drug-ndc-0001-of-0001.json` |
| Uncompressed JSON size | 246,856,096 bytes |
| ZIP CRC integrity check | PASSED |
| Internal JSON `last_updated` | 2026-12-11 |
| Filesystem modified timestamp | 2026-12-13 14:49:04 |
| SHA-256 | `8c29dc2fb576b08f17412981159757736c46dcd72f96463d6bf0614d0f0ee922` |

**Verification findings:**

- The archive exists at the expected local project path.
- The ZIP central directory was readable.
- The archive passed the ZIP CRC integrity test.
- The internal JSON metadata was successfully inspected.
- The JSON file was inspected without extracting the archive to disk.
- The complete JSON record count remains subject to confirmation in the source profiling step.

The internal `last_updated` value represents the source dataset's update metadata. The filesystem modification timestamp represents the local file's modification time. These timestamps must not be interpreted as the same event.

**Archive verification status: PASSED**

**Source release and record coverage verification: PARTIALLY COMPLETED**
### 2.2 FDA JSON Record and Schema Profile

**Source dataset:** FDA National Drug Code Directory
**Internal JSON file:** `drug-ndc-0001-of-0001.json`
**Source metadata date:** 2026-12-11
**Total records in JSON `results` array:** 138,921

The first product record was inspected to identify the available top-level data structure.

#### Product-level fields identified

- Product identifiers: `product_id`, `product_ndc`
- Product names: `brand_name`, `brand_name_base`, `generic_name`
- Labeler: `labeler_name`
- Dosage information: `dosage_form`, `route`
- Ingredients: `active_ingredients`
- Packaging: `packaging`
- Marketing information: `marketing_category`, `marketing_start_date`, `listing_expiration_date`
- Regulatory references: `application_number`, `spl_id`
- Product attributes: `finished`, `product_type`
- Additional structured metadata: `openfda`

#### Nested structures observed

**Active ingredients:**
- `name`
- `strength`

**Packaging:**
- `package_ndc`
- `description`
- `marketing_start_date`
- `marketing_end_date`, when present
- `sample`

**openfda:**
- Contains nested structured metadata, including manufacturer-related and SPL-related fields.

#### Preliminary coverage comparison

| Measurement | Records |
|---|---:|
| FDA JSON source records | 138,921 |
| PostgreSQL products records | 136,485 |
| Difference | 2,436 |

The source record count and database product count have different reconciliation contexts. The difference must not automatically be interpreted as missing products.

Previous FDA reconciliation work identified 136,485 unique NDCs from 138,921 source occurrences, with 2,436 excess occurrences handled under the documented batch-first source reconciliation policy.

#### Profiling limitations

- The 18 top-level fields were identified from the first inspected product record.
- Nested structures were inspected using representative sample products.
- Field completeness and nested-field coverage across the entire dataset have not yet been measured.
- A complete source-wide field profiling step remains pending.

**Profiling status:** PRELIMINARY SAMPLE PROFILE COMPLETED; FULL FIELD COVERAGE PENDING.
### 2.3 FDA Full Dataset Field Coverage and Nested Structure Profile

**Dataset records scanned:** 138,921
**Top-level fields identified:** 22
**Processing method:** Streaming JSON inspection
**Full JSON loaded into memory:** No

#### Top-Level Field Coverage

| Field | Records containing field | Field presence |
|---|---:|---:|
| `product_id` | 138,921 | 100.0000% |
| `product_ndc` | 138,921 | 100.0000% |
| `labeler_name` | 138,921 | 100.0000% |
| `dosage_form` | 138,921 | 100.0000% |
| `marketing_category` | 138,921 | 100.0000% |
| `marketing_start_date` | 138,921 | 100.0000% |
| `spl_id` | 138,921 | 100.0000% |
| `generic_name` | 138,918 | 99.9978% |
| `active_ingredients` | 136,337 | 98.1400% |
| `route` | 115,311 | 83.0047% |
| `brand_name` | 117,240 | 84.3933% |
| `application_number` | 101,318 | 72.9321% |
| `pharm_class` | 74,616 | 53.7111% |
| `listing_expiration_date` | 134,931 | 97.1279% |
| `marketing_end_date` | 3,986 | 2.8693% |
| `dea_schedule` | 6,330 | 4.5565% |
| `brand_name_suffix` | 8,532 | 6.1416% |

Field presence measures whether a key occurs in a JSON record. It does not necessarily mean that the field contains a non-null value.

For example, `brand_name_base` occurs in all 138,921 records, but 21,681 values are explicitly NULL.

#### Nested Structure Findings

**Active ingredients**
- Products containing an ingredient array: 136,337.
- Ingredient entries: 220,875.
- Ingredient `name` key occurrences: 220,875.
- Ingredient `strength` key occurrences: 220,859.

**Packaging**
- Products containing a packaging array: 138,921.
- Package entries: 257,252.
- `package_ndc` occurrences: 257,252.
- `description` occurrences: 257,252.
- `marketing_start_date` occurrences: 257,252.

**openFDA**
- Products containing an `openfda` object: 138,921.
- `rxcui` occurrences: 84,242.
- `manufacturer_name` occurrences: 112,006.
- `spl_set_id` occurrences: 112,006.
- `unii` occurrences: 109,901.
- `pharm_class_epc` occurrences: 32,645.
- `pharm_class_cs` occurrences: 17,487.
- `pharm_class_moa` occurrences: 15,853.
- `pharm_class_pe` occurrences: 14,197.

#### Route Distribution

The most frequently observed route values include:

| Route | Occurrences |
|---|---:|
| ORAL | 66,703 |
| TOPICAL | 29,229 |
| INTRAVENOUS | 7,088 |
| SUBCUTANEOUS | 3,855 |
| INTRAMUSCULAR | 2,466 |
| PERCUTANEOUS | 1,970 |
| INTRADERMAL | 1,530 |
| RESPIRATORY (INHALATION) | 1,430 |
| OPHTHALMIC | 1,429 |
| DENTAL | 1,340 |

These figures represent route occurrences, not necessarily distinct products. A product can have more than one route value.

#### Initial Source-to-Database Reconciliation Questions

| Data element | FDA source observations | Existing PostgreSQL count |
|---|---:|---:|
| Product records / occurrences | 138,921 | 136,485 products |
| Ingredient entries | 220,875 | 218,460 ingredient records |
| Package entries | 257,252 | 257,248 package records |

The product occurrence count and unique database NDC count are different measures. Earlier FDA reconciliation established 136,485 unique NDCs from 138,921 source occurrences.

The four-package difference and ingredient-count difference require further inspection of transformation, deduplication, and source-grain rules. They should not be classified as unexplained data loss without that investigation.

**Important profiling limitation:** Nested field occurrence counts measure key presence in nested objects. They do not independently establish non-null or non-empty values.

**Status:** Full dataset streaming profile completed; field-to-database transformation reconciliation pending.

## 3. Existing Source-Specific ETL Modules

The following source-specific Python modules were identified.

### 3.1 FDA

Directory: `src/etl/fda/`

- `extract.py`
- `transform.py`
- `load.py`
- `__init__.py`

### 3.2 DailyMed

Directory: `src/etl/dailymed/`

- `extract.py`
- `transform.py`
- `load.py`
- `__init__.py`

### 3.3 CMS NPPES

Directory: `src/etl/nppes/`

- `extract.py`
- `transform.py`
- `load.py`
- `__init__.py`

The existence of these modules confirms that source-specific ETL code is present. Their exact runtime behavior, configuration, and source-to-database mappings require separate code inspection and validation.

## 4. Shared ETL Infrastructure

Directory: `src/etl/common/`

Identified modules:

- `audit.py`
- `config.py`
- `database.py`
- `logging_config.py`
- `validation.py`
- `__init__.py`

Pipeline entry point:

- `src/etl/run_pipeline.py`

These shared components are candidates for reuse when additional pharmaceutical reference sources are integrated. Their interfaces and responsibilities will be inspected before designing new ETL modules.

The initial scan identified 40 files under `src/etl/`, including Python cache files. After excluding compiled cache files, 20 Python source files were listed in the actual ETL source inventory.

## 5. Existing Source-Management Files

The following files already exist:

- `data/raw/README.md`
- `data/raw/source_registry.csv`

The existing raw-data README and registry describe an earlier acquisition state and must be reconciled with the current filesystem inventory.

The workstream-level `research/source_integration/SOURCE_REGISTER.csv` will serve a different purpose: it will track source-level information and integration status for FDA, DailyMed, CMS NPPES, RxNorm, and RxClass.

The existing `data/raw/source_registry.csv` remains the file-level raw archive register. It should not be confused with the new source-level register.

## 6. Existing Registry Reconciliation Findings

### 6.1 FDA

- The registered target filename, `drug-ndc-0001-of-0001.json.zip`, matches the archive currently found in `data/raw/fda/`.
- The older registry does not contain verified file size, SHA-256, confirmed download timestamp, or archive integrity results.
- These metadata fields require verification before the registry can be considered fully reconciled.

### 6.2 DailyMed

- The older registry lists six files named `dm_spl_release_human_rx_part1.zip` through `dm_spl_release_human_rx_part6.zip`.
- Those filenames were not found in the current raw-file inventory.
- The currently identified archive is `dm_spl_daily_update_12112026.zip`.
- Its dataset scope and relationship to the previously registered full-release archives must be verified from the archive contents and official source metadata.
- The two archive naming conventions must not be treated as equivalent without evidence.

### 6.3 CMS NPPES

- The older registry describes the NPPES archive as not downloaded for the project.
- The current filesystem contains `NPPES_Data_Dissemination_November_2026_V2.zip`.
- The existing registry status is therefore stale and must be reconciled.
- The archive's internal contents, release metadata, and integrity remain to be checked.

## 7. Directory Status

| Directory | Discovery result |
|---|---|
| `data/raw/` | Exists; five files identified |
| `data/processed/` | Exists; zero files identified |
| `data/interim/` | Not found |
| `data/external/` | Not found |
| `src/etl/` | Exists; 40 files in the initial scan |

The absence of `data/interim/` and `data/external/` is an observation from the inspected directory structure, not a requirement to create these directories.

## 8. Additional Sources: RxNorm and RxClass

No RxNorm- or RxClass-named source files or source-specific ETL modules were found in the inspected source and ETL locations.

Their absence from these locations does not establish that no related data or references exist anywhere else in the project.

Both sources remain candidates for controlled integration after official source discovery, release assessment, schema inspection, and identifier compatibility analysis.

## 9. Outstanding Verification

The following items remain open:

1. Verify the internal contents of the FDA, DailyMed, and NPPES ZIP archives.
2. Perform archive integrity checks where appropriate.
3. Calculate SHA-256 checksums for the actual local archives.
4. Verify available source release identifiers and publication/update dates.
5. Inspect the existing ETL modules and identify their actual source-to-database mappings.
6. Inspect PostgreSQL schemas, tables, columns, constraints, relationships, and record counts.
7. Reconcile the existing `data/raw/source_registry.csv` with verified file-level evidence.
8. Document RxNorm and RxClass source specifications and integration requirements.

## 10. PostgreSQL Database Structure Inventory

**Database:** `pharmacyos`
**PostgreSQL version:** 17.11
**Schema:** `public`
**Connection verification:** Successful
**Inspection mode:** Read-only

### 10.1 Database Structure Summary

| Metric | Verified Result |
|---|---:|
| User schemas | 1 |
| Tables | 12 |
| Columns | 109 |
| Primary key constraints | 12 |
| Foreign key constraints | 13 |
| Unique constraints | 8 |
| Check constraints | 11 |
| Total constraints | 44 |
| Indexes | 29 |

### 10.2 Existing Tables

Pharmaceutical data:
- `products`
- `drug_ingredients`
- `product_packages`
- `dailymed_labels`
- `dailymed_label_products`

Healthcare provider data:
- `nppes_providers`
- `nppes_provider_taxonomies`

Operational foundation:
- `suppliers`
- `stock_lots`
- `inventory_movements`
- `sales`
- `sale_items`

### 10.3 Verified Foreign-Key Relationships

- `drug_ingredients.product_id` → `products.product_id`
- `product_packages.product_id` → `products.product_id`
- `dailymed_label_products.set_id` → `dailymed_labels.set_id`
- `dailymed_label_products.product_id` → `products.product_id`
- `nppes_provider_taxonomies.npi` → `nppes_providers.npi`
- `stock_lots.product_id` → `products.product_id`
- `stock_lots.supplier_id` → `suppliers.supplier_id`
- `inventory_movements.lot_id` → `stock_lots.lot_id`
- `inventory_movements.product_id` → `products.product_id`
- `inventory_movements.sale_id` → `sales.sale_id`
- `sale_items.lot_id` → `stock_lots.lot_id`
- `sale_items.product_id` → `products.product_id`
- `sale_items.sale_id` → `sales.sale_id`

### 10.4 Existing Database Indexes

A total of 29 indexes were identified, including primary-key indexes, unique indexes, and additional performance indexes.

Existing indexes include:
- Product name indexing.
- Ingredient-to-product indexing.
- Package-to-product indexing.
- Provider NPI and taxonomy uniqueness.
- Inventory movement lookup indexes.
- Sales date indexing.
- Stock expiration and product lookup indexes.

### 10.5 Initial Database Modeling Assessment

The existing database provides a relational foundation for pharmaceutical product, ingredient, package, labeling, and healthcare provider analysis.

The current model also contains operational tables for suppliers, stock, sales, and inventory movements. Their operational data availability must be assessed separately.

RxNorm and RxClass are not yet represented as verified source integrations. Their future integration should preserve standard source identifiers and classification relationships without overwriting existing FDA or DailyMed records.

### 10.6 Exact PostgreSQL Record Counts

Exact record counts were obtained using read-only `COUNT(*)` queries against all 12 existing PostgreSQL tables.

**Verification date:** December 15, 2026

| Table | Exact records | Data status |
|---|---:|---|
| `products` | 136,485 | Populated |
| `drug_ingredients` | 218,460 | Populated |
| `product_packages` | 257,248 | Populated |
| `dailymed_labels` | 303 | Populated |
| `dailymed_label_products` | 426 | Populated |
| `nppes_providers` | 112,753 | Populated |
| `nppes_provider_taxonomies` | 187,237 | Populated |
| `suppliers` | 0 | Empty |
| `stock_lots` | 0 | Empty |
| `inventory_movements` | 0 | Empty |
| `sales` | 0 | Empty |
| `sale_items` | 0 | Empty |
| **Total** | **912,912** | **7 populated tables** |

**Summary:**
- Total tables counted: 12
- Populated tables: 7
- Empty tables: 5
- Total records across populated tables: 912,912

The exact count for `drug_ingredients` is 218,460. This differs from the earlier PostgreSQL estimated row statistic of 218,302. The exact `COUNT(*)` result is authoritative for this inventory snapshot.

These counts describe the current local PostgreSQL database at the verification date. They are not source-provider publication counts and should not be interpreted as the number of records in the original downloadable archives.

The five empty operational tables do not currently support real supplier, stock, inventory movement, or sales analysis.

### 10.7 Database Inspection Safety

- PostgreSQL connection successfully verified.
- PostgreSQL version: 17.11.
- Database: `pharmacyos`.
- Schema inspected: `public`.
- All inspection queries ran within a read-only transaction.
- Exact record counts were retrieved without modifying data.
- No database tables or schemas were changed.

### 10.8 Verified ETL Source-to-Database Mapping

The existing source-specific ETL loader modules were statically inspected to identify their PostgreSQL destination tables.

| Source | Operation | Destination |
|---|---|---|
| FDA | INSERT with conflict handling | `products` |
| FDA | INSERT with conflict handling | `drug_ingredients` |
| FDA | INSERT with conflict handling | `product_packages` |
| DailyMed | INSERT | `dailymed_labels` |
| DailyMed | INSERT | `dailymed_label_products` |
| DailyMed | INSERT | `drug_ingredients` |
| DailyMed | Conditional UPDATE | `products.spl_id` |
| CMS NPPES | INSERT | `nppes_providers` |
| CMS NPPES | INSERT | `nppes_provider_taxonomies` |

#### DailyMed Product Crosswalk Update

The DailyMed loader contains the following conditional update:

```sql
UPDATE products
SET spl_id = :set_id
WHERE product_id = :product_id
  AND (spl_id IS NULL OR spl_id = :set_id)
```

This operation updates the FDA product's SPL reference when the existing `spl_id` is NULL or already matches the incoming SPL set identifier. It does not blindly overwrite a different existing SPL reference.

#### Shared Ingredient Destination

Both the FDA and DailyMed loaders contain INSERT operations targeting `drug_ingredients`.

This confirms that the table receives data from two source-specific ETL processes. Source-level provenance should therefore be considered when developing future transformations and reconciliation models.

#### Static Analysis Limitations

- ETL loader source code was inspected without executing the modules.
- INSERT and UPDATE destination statements were identified from source-code evidence.
- FDA conflict-handling clauses were identified separately from standalone UPDATE statements.
- The DailyMed `all_candidates.update(candidates)` operation is a Python set operation, not a database UPDATE.
- The static inspection does not constitute a new end-to-end ETL execution test.
- CMS NPPES conflict-handling behavior is not classified here beyond the identified INSERT destinations.

#### Mapping Status

The source-to-database destination mapping is documented from the inspected loader code. Runtime behavior and source-specific field-level lineage remain separate verification tasks.
### 10.9 FDA Package Count and Duplicate Content Reconciliation

The source-to-database package count difference was investigated using package-level identifiers and field comparisons.

#### Count reconciliation

| Metric | Count |
|---|---:|
| FDA source package entries | 257,252 |
| Distinct nonblank package NDCs | 257,248 |
| Duplicate package NDC groups | 4 |
| Excess duplicate occurrences | 4 |
| PostgreSQL `product_packages` records | 257,248 |

All inspected source package entries contained nonblank string-valued package NDC identifiers.

#### Duplicate package groups

Four package NDC identifiers occur twice in the FDA source snapshot:

| Package NDC | First marketing start date | Second marketing start date |
|---|---|---|
| `72043-2500-1` | 2018-01-10 | 2025-05-01 |
| `72603-133-25` | 2023-02-01 | 2025-07-15 |
| `72603-251-25` | 2023-02-01 | 2025-07-15 |
| `72603-474-25` | 2023-02-01 | 2025-07-15 |

The duplicate source variants share the same product NDC, package description, and sample value in the inspected records. Their `marketing_start_date` values differ.

#### Database reconciliation

- All four duplicate package NDC identifiers have corresponding PostgreSQL records.
- Each database record matches one of the inspected source variants.
- The displayed database values match the earlier source variant for each duplicate group.
- The database contains one row per package NDC because `product_packages.package_ndc` has a UNIQUE constraint.
- The FDA loader uses `ON CONFLICT (package_ndc) DO UPDATE`.

#### Interpretation and outstanding investigation

The four-record difference is explained at the identifier-count level by four excess duplicate source occurrences.

However, these are not four identical duplicate records: each group contains a conflicting `marketing_start_date`.

The reason the existing database retains the earlier variant has not yet been established. The loader's record preparation, deduplication, batching, execution order, and historical load state must be inspected before assigning a definitive cause.

**Count reconciliation:** EXPLAINED
**Duplicate identifier coverage:** VERIFIED
**Duplicate field consistency:** REVIEW REQUIRED
**Loader conflict-resolution behavior:** FURTHER INSPECTION REQUIRED

## 11. Execution and Safety Notes

- The initial file discovery was read-only.
- No source archives were extracted during the discovery step.
- No existing raw files were overwritten.
- No database records or schemas were modified.
- No new external datasets were downloaded.
- Filesystem presence is not equivalent to source validation.
- Unknown metadata remains unverified rather than estimated.

**Next workstream step:** Complete the PostgreSQL connection configuration and existing database source inventory.

<!-- PHARMACYOS_SOURCE_COVERAGE_FINAL_2026_12_16 -->

## 11. Consolidated Source Coverage & Integration Readiness
**Assessment date: 16 December 2026**

This section consolidates the verified local archive, ETL, and PostgreSQL
findings for the five planned pharmaceutical and healthcare data sources.

### 11.1 FDA — openFDA NDC

**Status: Implemented; unique-key reconciliation passed.**

- Local archive: `data/raw/fda/drug-ndc-0001-of-0001.json.zip`
- Archive size: 28,161,109 bytes.
- SHA-256: `8c29dc2fb576b08f17412981159757736c46dcd72f96463d6bf0614d0f0ee922`
- ZIP CRC test: PASS.
- FDA metadata `last_updated`: 2026-12-11.
- Source product records: 138,921.
- Unique product NDCs: 136,485.
- Package occurrences: 257,252.
- Unique package NDCs: 257,248.
- PostgreSQL products: 136,485.
- PostgreSQL product packages: 257,248.
- Product and package unique-key presence: 100% against the inspected database snapshot.
- Missing and extra product/package keys: zero.

**Outstanding data-quality limitations:**

Four duplicate package NDC groups have different `marketing_start_date`
values. `transform.py` currently applies
`drop_duplicates(subset=["package_ndc"])`, retaining the first occurrence
under Pandas' default behavior. The source-date selection policy remains
a review item. The package-level `marketing_end_date` is not retained by
the current transformation and database mapping.

### 11.2 DailyMed — Structured Product Labeling

**Status: Local archive and nested ZIP integrity passed; source-to-database reconciliation pending.**

- Local archive: `data/raw/dailymed/dm_spl_daily_update_12112026.zip`
- Archive size: 116,791,688 bytes.
- SHA-256: `94bb3b1fd9f2bc9bbbad17bdc5254de3c807b75ad5d4f9139e9c927bca50d519`
- Outer ZIP integrity: PASS.
- Nested ZIP archives: 350.
- Valid nested ZIP archives: 350.
- Nested ZIP errors: zero.
- Inner archive members: 1,400.
- XML documents: 350.
- Representative XML root: `{urn:hl7-org:v3}document`.

Category distribution:

| Category | Nested ZIPs | XML documents |
|---|---:|---:|
| Animal | 4 | 4 |
| Homeopathic | 41 | 41 |
| OTC | 145 | 145 |
| Other | 2 | 2 |
| Prescription | 158 | 158 |
| **Total** | **350** | **350** |

Manifest inventory:
- `files_added.txt`: 350 non-empty entries.
- `files_deleted_from_item.txt`: zero entries.
- `files_deleted.txt`: 396 non-empty entries.

Current PostgreSQL inventory:
- `dailymed_labels`: 303 rows.
- `dailymed_label_products`: 426 rows.
- `drug_ingredients`: shared with FDA contributions.

The difference between the 350 source XML files and 303 database labels
must not automatically be interpreted as missing data. Reconciliation
must account for the exact extraction, transformation, deletion,
selection, and loading rules before determining expected database counts.

### 11.3 CMS NPPES — National Provider Identifier Data

**Status: Implemented for a defined pharmacy-organization subset.**

- Local archive: `data/raw/nppes/NPPES_Data_Dissemination_November_2026_V2.zip`
- Archive size: 1,130,479,129 bytes.
- SHA-256: `c5a34fba9b2e04bcb87358a1e3f9f4bbfc79b49b71fb37b71f9de43570c18713`
- ZIP integrity: PASS.
- Total uncompressed archive content: 12,080,006,171 bytes.

CSV structure and exact scanned row counts:

| Dataset | Columns | Rows |
|---|---:|---:|
| NPIDATA | 330 | 9,891,116 |
| Endpoint | 19 | 609,854 |
| Practice locations | 10 | 1,284,848 |
| Other names | 4 | 866,962 |
| **Total** | — | **12,652,780** |

All four data CSVs completed streaming scans. All companion fileheader
comparisons matched. All scanned rows had the expected number of columns.

Current ETL selection policy:
1. Read the main `npidata` provider file.
2. Select Entity Type Code `2` organizations.
3. Require a valid 10-digit NPI.
4. Retain organizations with at least one of 12 configured pharmacy
   taxonomy codes.
5. Consolidate repeated pharmacy taxonomy codes for an NPI.
6. Preserve a positive primary-taxonomy flag when any repeated
   occurrence is marked `Y`.

The ETL does not currently integrate the endpoint, practice-location,
or other-name CSVs.

Current PostgreSQL inventory:
- `nppes_providers`: 112,753.
- `nppes_provider_taxonomies`: 187,237.
- Distinct provider NPIs: 112,753.
- Invalid stored NPIs: zero.
- Duplicate NPI-taxonomy pairs: zero.
- Provider-to-taxonomy relationship gaps: zero.
- Provider primary-flag mismatches: zero.
- Taxonomy rows outside the configured pharmacy code set: zero.

These checks establish internal database consistency for the stored
pharmacy-provider subset. They do not establish full source-to-database
NPI coverage. The 9,891,116 raw NPIDATA rows are not expected to equal
the filtered pharmacy subset count.

### 11.4 RxNorm — Normalized Drug Terminology

**Status: Not locally integrated; discovery completed.**

- No local RxNorm archive or data file was found.
- `data/raw/rxnorm`, processed/interim directories, and
  `src/etl/rxnorm` were not found.
- `get_source_paths()` does not currently permit `rxnorm`.
- No RxNorm PostgreSQL tables or ETL module were identified.
- NLM lists a December 7, 2026 full monthly release.

Before acquisition, determine whether the project requires the full
monthly release or Current Prescribable Content, and review the
corresponding licensing and access requirements.

### 11.5 RxClass — Drug Class and Membership API

**Status: Not locally integrated; API source identified.**

- No local RxClass archive or source directory was found.
- `src/etl/rxclass` was not found.
- No RxClass source configuration or PostgreSQL tables were identified.
- NLM provides API functions for class search, class members,
  class hierarchies, and class/RxNorm relationships.

RxClass should initially be evaluated as an API-based source rather
than assumed to be a static ZIP download. API response provenance,
relationship source/version, validation, and persistence requirements
must be specified before implementation.

### 11.6 Cross-Source Integration Readiness

| Source | Local data | ETL | PostgreSQL | Readiness |
|---|---|---|---|---|
| FDA NDC | Present | Present | Present | Implemented; key reconciliation passed |
| DailyMed SPL | Present | Present | Present | Reconciliation required |
| CMS NPPES | Present | Present | Present | Pharmacy subset; source reconciliation required |
| RxNorm | Absent | Absent | Absent | Planned |
| RxClass | Absent | Absent | Absent | Planned API integration |

### 11.7 Registry Governance

`research/source_integration/SOURCE_REGISTER.csv` is the source-level
register for the five planned datasets.

`data/raw/source_registry.csv` remains a separate file-level archive
register. Its existing entries require reconciliation with the actual
local archive filenames and metadata. It must not be confused with the
source-level register.

### 11.8 Phase Boundary

The present work completes initial source discovery, archive metadata
inspection, and integration-readiness assessment. It does not declare
Advanced Data Quality closed and does not start Pharmaceutical
Intelligence Research. That phase remains PLANNED — NOT STARTED pending
the required handoff and explicit approval.

<!-- BEGIN PHARMACYOS DAILYMED SCOPE RECONCILIATION -->
## DailyMed Archive and ETL Scope Reconciliation

**Assessment date:** 2026-12-16
**Source archive:** `data/raw/dailymed/dm_spl_daily_update_12112026.zip`
**Archive size:** 116,791,688 bytes
**SHA-256:** `94bb3b1fd9f2bc9bbbad17bdc5254de3c807b75ad5d4f9139e9c927bca50d519`

### Archive integrity and coverage

- Outer archive ZIP integrity: PASS.
- Outer archive members: 353 (350 nested ZIP archives and 3 text manifests).
- Nested ZIP archives validated: 350/350.
- XML documents inspected: 350.
- XML documents successfully parsed: 350.
- XML parsing errors: 0.
- Documents containing exactly one `setId`: 350.
- Documents without `setId`: 0.
- Documents with multiple `setId` elements: 0.

### Source category inventory

| Category | Source XML documents | Selected by current ETL |
|---|---:|---:|
| Prescription | 158 | 158 |
| OTC | 145 | 145 |
| Animal | 4 | 0 |
| Homeopathic | 41 | 0 |
| Other | 2 | 0 |
| **Total** | **350** | **303** |

### Source-to-database identifier reconciliation

- Distinct XML `setId` root values: 350.
- Distinct XML `setId` extension values: 0.
- Distinct PostgreSQL `dailymed_labels.set_id` values: 303.
- XML root identifiers matched to PostgreSQL: 303.
- Source identifiers not present in PostgreSQL: 47.
- PostgreSQL identifiers absent from XML root identifiers: 0.
- XML parsing errors: 0.

### Current ETL selection policy

`src/etl/dailymed/extract.py` defines:

`TARGET_CATEGORIES = {"prescription", "otc"}`

The extraction function selects only nested ZIP members in these categories. The 47 Animal, Homeopathic and Other documents are therefore excluded before transformation under the current configured scope.

**Assessment:** The 303 database records reconcile completely against the 303 source documents selected by the current ETL. This is a successful reconciliation within the configured scope, not full integration of all 350 archive documents.
<!-- END PHARMACYOS DAILYMED SCOPE RECONCILIATION -->

<!-- BEGIN PHARMACYOS SOURCE INTEGRATION FINAL INVENTORY -->
## Data Source Integration & Expansion — Verified Integration Status

**Verification date:** 2026-12-16
**Scope:** Public-source ingestion, PostgreSQL persistence, source reconciliation and provenance.

| Source | PostgreSQL integration | Verified scope |
|---|---|---|
| FDA openFDA / NDC | Implemented | 136,485 unique product NDCs; 257,248 unique package NDCs |
| DailyMed / SPL | Implemented | 303 prescription/OTC labels; 426 label-product links; 350 XML documents inspected |
| RxNorm | Implemented | Six tables; 83,087 concepts; 248,232 atoms; 2,600,682 relationships; 3,391,518 attributes |
| RxClass | Implemented | 22,667 classes; 10 source-version records; 327 sampled membership rows |
| CMS NPPES | Implemented | 112,753 pharmacy organizations; 187,237 taxonomy pairs |

### FDA openFDA / NDC

- Archive: `drug-ndc-0001-of-0001.json.zip`
- Source metadata last updated: 2026-12-11.
- 138,921 source product records; 136,485 unique product NDCs.
- 257,252 package occurrences; 257,248 unique package NDCs.
- Product and package key-presence reconciliation passed.
- Known limitations: conflicting `marketing_start_date` values in four duplicate package NDC groups; package-level `marketing_end_date` is not retained.

### DailyMed / SPL

- Archive: `dm_spl_daily_update_12112026.zip`; daily update 2026-12-11.
- 350/350 nested ZIP archives validated; 350/350 XML documents parsed.
- Source categories: animal 4, homeopathic 41, OTC 145, other 2, prescription 158.
- Configured ETL scope is prescription and OTC: 303 labels and 426 label-product links.
- The 47 documents in animal, homeopathic and other categories are excluded by the configured ETL policy, not unexplained reconciliation failures.
- Shared `drug_ingredients` contains 218,460 DailyMed ingredient rows.

### RxNorm

- Archive: `RxNorm_full_prescribe_12072026.zip`.
- Release: Current Prescribable Content, 2026-12-07.
- Archive size: 75,153,777 bytes.
- SHA256: `aed29ece757239fb5fab943ae4ac779576b781c13631b497ad0f370885389487`.
- Six PostgreSQL tables: `rxnorm_concepts`, `rxnorm_atoms`, `rxnorm_relationships`, `rxnorm_attributes`, `rxnorm_ndc_crosswalk`, `rxnorm_fda_package_crosswalk`.
- FDA crosswalk: 336,580 rows; 164,965 distinct normalized FDA NDCs with direct source NDC assertions.
- These are source-level NDC assertions; they do not establish complete clinical equivalence.

### RxClass

- API base: `https://rxnav.nlm.nih.gov/REST/rxclass`.
- PostgreSQL tables: `rxclass_classes`, `rxclass_source_versions`, `rxclass_memberships`.
- Class catalogue: 22,667 records across 13 class types.
- Source-version register: 10 relationship sources.
- Membership sample: 327 rows from five stratified FDA-crosswalk RxCUI queries.
- Independent verification: zero orphan class references and zero duplicate natural membership keys.
- Membership coverage is a sample, not all 13,362 crosswalk RxCUIs.

### CMS NPPES

- Local archive: `NPPES_Data_Dissemination_November_2026_V2.zip`.
- Main `npidata` file: 9,891,116 rows.
- Current ETL scope: Entity Type Code 2, valid 10-digit NPI, and 12 pharmacy taxonomy codes.
- Database: 112,753 providers and 187,237 provider-taxonomy pairs.
- Source-to-database reconciliation: zero missing/extra NPIs, zero missing/extra taxonomy pairs, zero primary-flag mismatches.
- The `endpoint`, `pl`, and `othername` datasets are not integrated. A newer December 2026 release listing was identified and remains a source-refresh item.

### Scope and interpretation

"Implemented" means the stated source scope has been ingested or retrieved and persisted in PostgreSQL. It does not mean every dataset offered by the provider has been integrated. Source exclusions, partial API sampling, and attribute-level limitations are explicitly retained above.
<!-- END PHARMACYOS SOURCE INTEGRATION FINAL INVENTORY -->
