# PharmacyOS — ETL Architecture & Data Engineering Guide

**Project:** PharmacyOS — Starter Edition\
**Document:** ETL_README.md\
**Scope:** FDA NDC, DailyMed SPL, and CMS NPPES public data pipelines\
**Status:** Architecture and implementation specification for the MVP

---

## 1. Purpose and Scope

This document describes how PharmacyOS acquires, stages, cleans, validates, reconciles, and loads public pharmaceutical and pharmacy-organization data.

The ETL layer has three source-specific pipelines:

1. **FDA NDC Directory** — drug product and package listing information.
2. **DailyMed SPL** — Structured Product Labeling documents and selected label content.
3. **CMS NPPES** — National Provider Identifier records used to identify pharmacy organizations and their reported locations.

The pipelines share infrastructure but do **not** share source-specific parsing or business rules. FDA JSON, DailyMed XML/SPL, and NPPES CSV have different structures and validation requirements.

### MVP boundaries

- Use public source data only for the catalogue, labels, and organization directory.
- Use synthetic data for operational pharmacy activity such as suppliers, purchases, inventory, stock lots, and sales.
- Do not ingest real patient or prescription records.
- Prescription processing, insurance/PBM claims, controlled-substance workflows, production HIPAA controls, authentication, and multi-location operations are outside this starter edition.
- Public listings are not proof of clinical suitability, current commercial availability, pharmacy licensure, or credentialing.

---

## 2. ETL Architecture

ETL means **Extract, Transform, Load**:

- **Extract:** read or download source files and preserve the original source.
- **Transform:** parse, normalize, clean, and map source fields into project data structures.
- **Load:** write validated records to PostgreSQL using controlled transactions and repeatable keys.

### 2.1 Shared architecture

Each source has its own `extract.py`, `transform.py`, and `load.py`. Reusable technical services live in `common/`.

| Component | Responsibility | What it must not do |
|---|---|---|
| `common/config.py` | Read environment variables, project paths, batch sizes, and source settings. | Store passwords in source code or print secrets. |
| `common/database.py` | Create SQLAlchemy engine/session helpers and manage database transactions. | Contain FDA, SPL, or NPPES parsing rules. |
| `common/logging_config.py` | Configure consistent console and file logging. | Log credentials or sensitive connection strings. |
| `common/validation.py` | Provide reusable low-level checks (required values, blank strings, safe parsing). | Replace source-specific business validation. |
| `common/audit.py` | Record ETL run metadata, counts, status, and source provenance. | Silently discard rejected records. |
| `fda/` | FDA-specific extraction, transformation, validation orchestration, and loading. | Treat package rows as independent drug products. |
| `dailymed/` | DailyMed API/ZIP/XML extraction and SPL parsing. | Match labels to products by name similarity alone. |
| `nppes/` | NPPES ZIP/CSV extraction and organization/location filtering. | Treat every NPI record as a pharmacy. |
| `run_pipeline.py` | Provide a single entry point to run selected source pipelines. | Run every large source automatically without an explicit selection. |

### 2.2 Data flow

```text
Official public source
        |
        v
data/raw/<source>/          Original downloaded file; immutable
        |
        v
Source-specific Extract
        |
        v
data/staging/<source>/      Parsed intermediate records
        |
        v
Source-specific Transform
        |
        v
Validation + rejected records
        |
        +----> data/sample/ or rejected-record output (diagnostic use)
        |
        v
data/processed/<source>/    Clean, normalized load-ready data
        |
        v
PostgreSQL transaction / upsert
        |
        v
Audit counts + reconciliation + run log
```

The original files in `data/raw/` must not be edited in place. A new source release should be stored as a separate file or versioned run.

---

## 3. Source-Specific Pipelines

### 3.1 Source comparison

| ETL stage | FDA NDC Directory | DailyMed SPL | CMS NPPES |
|---|---|---|---|
| **Extract** | Read the downloaded ZIP and parse its JSON file. | Read the selected DailyMed daily ZIP or retrieve selected SPL records through the official REST API; parse XML. | Read the downloaded ZIP and stream the primary CSV plus relevant reference CSV files. |
| **Transform** | Normalize NDC, product name, brand name, labeler/manufacturer, dosage form, and product/package relationships. | Parse SPL Set ID, title, version/date, ingredients, strength, dosage form, indications, warnings, and NDC cross-references where present. | Normalize NPI, entity type, organization name, primary address, taxonomy, and selected other-name/practice-location records. |
| **Validation** | Check required identifiers and fields, NDC format/structure, duplicate keys, and product/package relationships. | Check XML well-formedness, required SPL identifiers, parseable sections, Set ID/version consistency, and defensible NDC crosswalks. | Check 10-digit NPI format/check digit where implemented, entity type, taxonomy values, required organization fields, and duplicate NPI records. |
| **Load target** | Drug product catalogue and, if modeled separately, package records. | Drug-label records and ingredient/label relationships. | Pharmacy organization records and separately modeled additional locations/names. |
| **Main risk** | Confusing a product-level NDC with a package-level NDC or collapsing packages into one product. | One drug can have multiple labels/versions; a label is not necessarily a one-to-one product record. | The file contains many provider types; large file size and multiple reference files require filtering and memory-aware processing. |

### 3.2 FDA — product and package distinction

FDA NDC data can represent product-level and package-level identifiers. PharmacyOS must preserve the source identifiers and their relationships.

Rules:

- Keep the NDC exactly as supplied as a source identifier; do not silently strip meaningful formatting or convert it to a number.
- Preserve product-level and package-level records separately when the source provides both.
- Do not assume that one package equals one distinct drug product.
- Normalize descriptive fields such as product name, brand name, dosage form, and labeler/manufacturer without overwriting the raw source values.
- Use a stable source key for repeatable loading and duplicate prevention.
- Record the source file name and retrieval/release metadata.

**Regulatory interpretation:** inclusion in the NDC Directory is not, by itself, evidence that FDA has approved a product.

### 3.3 DailyMed — label and product matching

DailyMed publishes Structured Product Labeling (SPL) documents. A single medicine may have multiple label records, versions, or labelers.

Rules:

- Preserve `SPL Set ID` as the principal label identity; preserve version/effective or updated dates where available.
- Do not assume that one SPL Set ID equals one FDA product.
- Store NDC cross-references as explicit relationships, not as a guessed name-based join.
- Use FDA NDC values, SPL identifiers, and other authoritative identifiers when establishing a crosswalk.
- Product-name similarity may be used to create a *candidate for manual review*, never as the sole basis for an automatic relationship.
- Keep source label metadata separate from parsed label sections.
- Retain the source XML or ZIP unchanged in `data/raw/dailymed/`.

For the first iteration, process only the selected moderate-size DailyMed sample/archive already obtained for this project. Do not expand to the multi-gigabyte full release unless there is a demonstrated requirement.

### 3.4 CMS NPPES — pharmacy organization filtering

NPPES includes many provider types, not only pharmacies. PharmacyOS must explicitly define its initial population.

Initial MVP scope:

- Focus on **Type 2 organization records** that have a verified pharmacy-related taxonomy code.
- Keep taxonomy code and taxonomy description as source attributes.
- Validate taxonomy codes against the official taxonomy reference applicable to the source release; do not invent or infer codes from organization names.
- Keep the primary practice address on the organization record.
- Process the Other Name Reference File and Practice Location Reference File as related data where needed.
- Inspect the Endpoint Reference File, but do not force endpoint data into the core pharmacy organization table if the MVP has no use for it.
- Keep Type 1 individual providers out of the initial pharmacy-organization population unless a later requirement explicitly includes individual pharmacists.

**Important:** an NPI is an identifier. NPI issuance does not establish state licensure, credentialing, current operating status, or authorization to dispense.

### 3.5 NPPES reference files

| NPPES file | Intended use in PharmacyOS | MVP handling |
|---|---|---|
| Primary NPI data file | NPI, entity type, legal organization name, primary address, taxonomy. | Required; stream and filter rather than loading the full file into memory. |
| Other Name Reference File | Other names associated with Type 2 NPIs. | Inspect and retain relevant names for selected pharmacy organizations. |
| Practice Location Reference File | Non-primary practice locations for Type 1 and Type 2 NPIs. | Inspect and retain relevant locations where useful; model separately from the primary address. |
| Endpoint Reference File | Electronic endpoints associated with NPIs. | Inspect schema and document availability; defer loading unless a defined MVP feature needs it. |

---

## 4. Extract, Transform, Load Methodology

### 4.1 Extract

- Download only from official FDA, DailyMed/NLM, and CMS sources.
- Use HTTPS.
- Save files under `data/raw/<source>/`.
- Preserve original filenames and do not edit source archives.
- Record source URL, retrieval timestamp, source release/date if provided, file size, and SHA-256 checksum.
- For API extraction, record endpoint, query parameters, page/cursor, response status, and retrieval time.
- Support retries and timeouts for network requests; avoid uncontrolled repeated downloads.
- Do not assume a local file exists until the pipeline verifies its path and readability.

### 4.2 Transform

- Parse each source according to its own format and schema.
- Normalize whitespace and empty values consistently.
- Preserve original source values when normalization changes representation.
- Standardize dates to a documented format and timezone policy.
- Keep identifiers as strings, not numeric types.
- Separate entities that have different grains (for example, drug product vs package, label vs ingredient, organization vs practice location).
- Do not invent missing values. Use null/unknown and track missingness.
- Keep transformation code deterministic so the same input produces the same output.

### 4.3 Load

- Load only validated, processed records.
- Use database transactions so a failed batch can be rolled back safely.
- Use stable natural/source keys and PostgreSQL `INSERT ... ON CONFLICT` or SQLAlchemy equivalent where appropriate.
- Avoid deleting existing records simply because they are absent from a partial or incremental source file.
- Keep raw and processed files as reproducible evidence of the input and output.
- Store run-level counts and errors in audit logs.

---

## 5. Data Mapping

The final mapping must be reconciled with `database/schema.sql` before production loading. The current starter schema contains operational tables, but public-source entities may require additional tables.

| Source | Source fields / concepts | Proposed PharmacyOS target | Key / relationship |
|---|---|---|---|
| FDA NDC | NDC, product name, brand name, dosage form, strength, labeler/manufacturer, marketing status if available | `products` | Stable FDA product identifier; retain NDC as text. Package-level identifiers should be modeled separately if included. |
| FDA NDC | Package NDC and package description | `product_packages` (proposed) | Foreign key to product; do not collapse into product row. |
| DailyMed SPL | Set ID, title, version, published/updated date, source status | `drug_labels` (proposed) | SPL Set ID plus version or another source-defined version key. |
| DailyMed SPL | Active ingredient, strength, dosage form | `drug_ingredients` or label-ingredient relationship (proposed) | Preserve source relationship and strength text; do not assume ingredient names alone are unique. |
| DailyMed SPL | NDC references | `label_ndc_crosswalk` (proposed) | Explicit many-to-many relationship between label and NDC/product/package as justified by source data. |
| CMS NPPES | NPI, entity type, legal business name, primary address, taxonomy | `pharmacy_organizations` (proposed) | NPI is the stable source identifier. |
| CMS NPPES | Other names | `pharmacy_other_names` (proposed) | Related to NPI; keep name type/source. |
| CMS NPPES | Additional practice locations | `pharmacy_locations` (proposed) | Related to NPI; primary and additional addresses remain distinguishable. |
| CMS NPPES | Endpoints | Deferred / `pharmacy_endpoints` (future) | Not required for the initial MVP. |
| All pipelines | Run ID, source file, source release, timestamps, counts, status | `etl_runs` (proposed) | Run-level audit record. |
| All pipelines | Rejected row, reason, source locator | `etl_rejects` (proposed) | Diagnostic record; avoid storing unnecessary sensitive content. |

**Schema gate:** before implementing `load.py`, compare this mapping with the actual `database/schema.sql`. Do not write loaders that assume proposed tables already exist. Add and review the required migrations/schema changes first.

---

## 6. Data Cleaning Rules

| Data issue | Rule |
|---|---|
| Missing required source identifier | Reject the record and record a reason. |
| Blank optional descriptive field | Store as null/empty according to the target schema; do not fabricate a value. |
| Identifier stored as a number | Convert/read as text to preserve leading zeros and formatting. |
| Duplicate source record | Resolve using the source-defined key and version semantics; log duplicate counts. |
| Conflicting values across releases | Preserve source version/provenance and apply a documented update policy. |
| Invalid date | Reject or quarantine the affected record; do not silently substitute today's date. |
| Unrecognized taxonomy | Retain for review or exclude from the pharmacy subset with a reason; do not guess. |
| Product/package ambiguity | Keep separate until the source relationship is established. |
| SPL parsing gap | Preserve the source label and mark the parsed section as unavailable; do not fabricate content. |
| Address formatting | Normalize for search/display while preserving source address fields where practical. |

---

## 7. Validation Framework

Validation is performed at multiple levels.

### 7.1 File-level checks

- File exists and is readable.
- ZIP archive integrity passes before extraction.
- Expected member files are present.
- File size and checksum are recorded.
- Source format matches expectation (JSON, XML, or CSV).

### 7.2 Record-level checks

- Required identifiers are present.
- Identifiers are stored as strings.
- Values conform to source-specific formats where defined.
- XML parses successfully.
- Dates and numeric fields parse safely.
- Duplicate keys and conflicting versions are detected.
- NPPES entity type and taxonomy are checked against source values/reference data.

### 7.3 Relationship-level checks

- FDA package records point to valid product records where the source supplies that relationship.
- DailyMed label-to-NDC relationships are supported by explicit identifiers.
- NPPES additional names and locations reference an existing NPI.
- Foreign-key and uniqueness constraints pass after load.

### 7.4 Rejection policy

Invalid records must not disappear silently. Write rejected records or a safe diagnostic representation to a source-specific rejection output and include:

- source name and source file;
- source row number, XML/ZIP member, or SPL Set ID where available;
- rejection reason;
- pipeline run ID;
- timestamp.

Do not log secrets. Avoid copying unnecessary personal/provider data into general application logs.

---

## 8. Database Loading Strategy

- PostgreSQL is the target relational database.
- Use SQLAlchemy and the configured PostgreSQL driver.
- Use transactions for each controlled batch.
- Prefer bulk inserts for larger datasets.
- Use upserts for stable source keys so reruns do not create duplicate records.
- Enforce primary keys, unique constraints, foreign keys, and appropriate indexes in the database.
- Keep public reference data separate from synthetic operational demo data.
- Do not load source files directly into operational tables such as `sales` or `stock_lots`.
- Record source provenance on loaded entities or in linked source/audit tables.

### Suggested minimum public-data tables

The existing starter schema should be reviewed and extended only as needed. Likely public-data entities are:

1. `products` — FDA product catalogue.
2. `product_packages` — optional separate FDA package grain.
3. `drug_labels` — DailyMed SPL metadata and selected sections.
4. `drug_ingredients` / label-ingredient relationship — parsed ingredients.
5. `label_ndc_crosswalk` — explicit label-to-NDC relationships.
6. `pharmacy_organizations` — selected NPPES pharmacy organizations.
7. `pharmacy_other_names` — relevant other names.
8. `pharmacy_locations` — additional practice locations.
9. `etl_runs` and optionally `etl_rejects` — pipeline observability.

This is a proposed target model, not a claim that all tables already exist.

---

## 9. Batch Processing and Memory Management

The project environment has limited local compute and network bandwidth. Pipelines must favor bounded memory use.

| Source | Recommended approach | Initial scope |
|---|---|---|
| FDA JSON ZIP | Read the JSON archive and process product/package collections in manageable batches; avoid unnecessary copies of the full object graph. | Existing downloaded NDC archive; extract only fields required by the MVP. |
| DailyMed ZIP/XML | Iterate ZIP members and parse XML one label at a time or in small batches; clear parsed XML elements after use. | Selected moderate-size daily update/sample, not the multi-part full release. |
| DailyMed API | Use bounded page sizes, timeouts, retries, and a saved progress/checkpoint file. | Optional alternative for a small curated label sample. |
| NPPES ZIP/CSV | Stream CSV rows or use Pandas `chunksize`; filter to relevant entity/taxonomy records before retaining them. | Monthly V2 archive; do not read the entire CSV into memory. |

Additional rules:

- Start with conservative batch sizes (for example, 500–2,000 rows for CSV/database operations) and adjust after measuring.
- Do not extract all DailyMed full-release archives at once.
- Do not load large CSV files with a single unbounded `pandas.read_csv()` call.
- Write intermediate outputs incrementally.
- Make long downloads restartable where practical.
- Check free disk space before extraction.
- Avoid repeatedly parsing the same raw source if a verified processed output already exists for the same source checksum and transformation version.

---

## 10. Logging and Error Handling

Each pipeline run should log:

- pipeline/source name;
- run ID;
- start and end time;
- source file or API endpoint;
- source release and checksum when available;
- records read, accepted, rejected, and loaded;
- batch number and progress;
- warnings and error summaries;
- final status (`SUCCESS`, `PARTIAL`, or `FAILED`).

Use Python's `logging` module. Write logs under the project `logs/` directory, with console output for interactive runs.

Error handling principles:

- Fail early for missing files, invalid ZIP archives, missing required columns, or database connection failures.
- Retry transient network failures with bounded attempts and backoff.
- Do not retry permanent parsing/validation failures indefinitely.
- Roll back the affected database transaction on load failure.
- Preserve enough context to reproduce and diagnose an error.
- A partial run must be clearly distinguished from a successful complete run.

---

## 11. Idempotency and Duplicate Prevention

A pipeline is **idempotent** when rerunning the same source input does not create duplicate or inconsistent target records.

Implementation rules:

- Define a stable source key for each entity before writing its loader.
- Use source identifiers such as FDA NDC/product keys, SPL Set ID plus version semantics, and NPI.
- Use database unique constraints as the final protection against duplicates.
- Use upsert/update policies that are explicit about which source fields may change.
- Do not treat a changed source file as identical merely because its filename is unchanged; compare checksums and release metadata.
- Do not delete records just because they are absent from a partial update.
- Record the transformation code/version used for a run where practical.

---

## 12. Data Lineage, Audit Trail, and Reconciliation

Every processed dataset should be traceable back to its source.

### 12.1 Provenance fields

Capture as applicable:

- source system (`FDA_NDC`, `DAILYMED_SPL`, `CMS_NPPES`);
- source URL;
- original filename;
- source release/date;
- retrieval timestamp;
- file size;
- SHA-256 checksum;
- pipeline run ID;
- transformation version;
- processing timestamp.

### 12.2 Reconciliation metrics

For every run, calculate and report:

| Metric | Meaning |
|---|---|
| `records_read` | Source records encountered. |
| `records_accepted` | Records that passed transformation and validation. |
| `records_rejected` | Records rejected or quarantined, with reasons. |
| `records_loaded` | Records inserted or updated in PostgreSQL. |
| `duplicate_records` | Duplicate source keys detected. |
| `parse_errors` | JSON/XML/CSV parsing failures. |
| `relationship_errors` | Missing or invalid cross-reference/foreign-key relationships. |

At minimum, reconcile:

`records_read = records_accepted + records_rejected`

If the pipeline intentionally skips non-target records (for example, non-pharmacy NPPES records), report them separately as `records_filtered`; do not misclassify them as malformed records.

Loaded counts may differ from accepted counts because existing rows can be updated or unchanged during an idempotent upsert. Report inserts, updates, and unchanged rows separately when feasible.

---

## 13. Pipeline Execution Instructions

Run commands from the project root:

`E:\Projects\pharmacy-management-system`

Activate the virtual environment in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Set the project root on Python's import path for the current PowerShell session:

```powershell
$env:PYTHONPATH = (Get-Location).Path
```

The intended command interface will be source-selective, for example:

```powershell
python -m src.etl.run_pipeline --source dailymed
python -m src.etl.run_pipeline --source fda
python -m src.etl.run_pipeline --source nppes
```

These commands are the planned interface. They should be used only after the corresponding pipeline modules and command-line arguments have been implemented and tested. Do not assume the current placeholder `run_pipeline.py` already performs extraction or loading.

Recommended implementation order:

1. Implement and test shared configuration, logging, validation, audit, and database helpers.
2. Confirm PostgreSQL schema and add the required public-source tables/migrations.
3. Implement FDA extraction and transformation; validate outputs before loading.
4. Implement DailyMed extraction and XML parsing for the selected moderate-size dataset.
5. Implement NPPES streaming and pharmacy organization filtering.
6. Add integration tests and run reconciliation checks.
7. Add the command-line orchestrator only after individual pipelines work.

---

## 14. Known Limitations and Data Interpretation

- **FDA NDC:** NDC Directory listing does not mean FDA approval. Marketing status and listing data must be interpreted according to FDA documentation.
- **DailyMed:** SPL content is labeling information. It is not, by itself, proof of current market availability or a complete clinical decision-support source.
- **NPPES:** NPI issuance does not verify licensure, credentialing, current operation, or dispensing authority. Taxonomy is a provider-reported classification and should be treated accordingly.
- **Cross-source matching:** product names are not unique identifiers. Automatic joins must use explicit identifiers and preserve uncertain matches for review.
- **Coverage:** the selected DailyMed sample is intentionally limited and must not be described as a complete national drug-label dataset.
- **Operational data:** sales, inventory, supplier, and purchasing data in the MVP are synthetic unless explicitly documented otherwise.
- **Schema:** proposed public-data tables may not yet exist in the current `database/schema.sql`; schema changes are required before the related loaders can run.
- **Regulatory status:** this starter project is a portfolio/demo system, not a production pharmacy system or a compliance certification.

---

## 15. Testing Strategy

Testing should cover unit, integration, and data-quality behavior.

### 15.1 Unit tests

- FDA JSON parsing and product/package separation.
- NDC normalization and required-field validation.
- DailyMed XML parsing, missing sections, Set ID extraction, and multiple versions.
- NPPES CSV chunk parsing, entity-type filtering, taxonomy filtering, and NPI validation.
- Shared configuration, logging, and audit helpers.

### 15.2 Integration tests

- PostgreSQL connection and transaction rollback.
- Insert and rerun/upsert behavior.
- Unique and foreign-key constraints.
- Label-to-NDC and organization-to-location relationships.
- Reconciliation count calculations.

### 15.3 Test data

- Use small, non-sensitive fixtures in `tests/fixtures/` or `data/sample/`.
- Do not commit large raw archives or secrets.
- Include malformed and edge-case records to test rejection behavior.
- Tests should not depend on a live external API; mock network responses or use saved small fixtures.
- Keep a separate optional smoke test for checking that an official source endpoint is reachable.

### 15.4 Acceptance criteria for an MVP pipeline

A source pipeline is ready for demonstration when:

- it can identify and read the expected source input;
- it produces documented, deterministic processed output;
- invalid records are counted and explained;
- accepted records satisfy source-specific validation;
- rerunning the same input does not create duplicates;
- database writes are transactional;
- run counts and source provenance are recorded;
- tests pass on a small fixture without requiring a full data release.

---

## 16. Folder and File Responsibilities

| Path | Purpose |
|---|---|
| `data/README.md` | Data directory overview, source policy, and data handling notes. |
| `data/source_registry.csv` | Registry of source names, official URLs, formats, local files, release metadata, and verification fields. |
| `data/ETL_README.md` | This ETL architecture and implementation guide. |
| `data/raw/` | Original downloaded source files; do not edit. |
| `data/staging/` | Parsed intermediate data used during transformation. |
| `data/processed/` | Cleaned, validated, load-ready outputs. |
| `data/sample/` | Small fixtures and demo extracts for development/testing. |
| `src/etl/common/` | Shared technical utilities. |
| `src/etl/fda/` | FDA-specific ETL modules. |
| `src/etl/dailymed/` | DailyMed-specific ETL modules. |
| `src/etl/nppes/` | NPPES-specific ETL modules. |
| `src/etl/run_pipeline.py` | Source-selective pipeline entry point. |
| `database/schema.sql` | PostgreSQL schema; must be updated for any proposed new target tables. |
| `tests/` | Unit and integration tests. |
| `logs/` | Runtime logs; do not commit secrets or unnecessary personal data. |

---

## 17. Official Source References

Use official documentation as the authority for source schemas and update procedures:

- **FDA NDC Directory:** https://open.fda.gov/apis/drug/ndc/
- **FDA openFDA downloads:** https://download.open.fda.gov/
- **DailyMed home:** https://dailymed.nlm.nih.gov/dailymed/
- **DailyMed REST API support:** https://dailymed.nlm.nih.gov/dailymed/app-support-web-services.cfm
- **DailyMed SPL resources:** https://dailymed.nlm.nih.gov/dailymed/spl-resources.cfm
- **CMS NPPES download files:** https://download.cms.gov/nppes/NPI_Files.html
- **CMS NPPES data dissemination:** https://www.cms.gov/medicare/regulations-guidance/administrative-simplification/data-dissemination

Always verify current source documentation, release names, and schemas before changing extraction logic.
