

<!-- PHARMACYOS_PROVENANCE_FINAL_2026_12_16 -->

## Current Source-to-Database Provenance
**Verified: 16 December 2026**

### FDA NDC

**Origin:** U.S. FDA openFDA National Drug Code Directory.

**Local artifact:** `data/raw/fda/drug-ndc-0001-of-0001.json.zip`

**Lineage:**

`FDA NDC JSON → FDA extraction → product/ingredient/package transformation → PostgreSQL`

| Source object | Current destination |
|---|---|
| Product listing | `products` |
| Active ingredient array | `drug_ingredients` |
| Packaging array | `product_packages` |

Product NDC and package NDC key presence were reconciled at 100%
against the inspected PostgreSQL snapshot.

Provenance limitations:
- Four package NDC keys have multiple source variants with different
  marketing start dates.
- The current transform retains the first occurrence.
- Package-level marketing end date is not retained.

### DailyMed SPL

**Origin:** U.S. National Library of Medicine DailyMed SPL resources.

**Local artifact:** `data/raw/dailymed/dm_spl_daily_update_12112026.zip`

**Lineage:**

`DailyMed outer ZIP → nested ZIP packages → SPL XML → XML transformation → PostgreSQL`

| Source object | Current destination |
|---|---|
| SPL document metadata | `dailymed_labels` |
| SPL-to-product associations | `dailymed_label_products` |
| Extracted ingredients | `drug_ingredients` |

All 350 nested ZIP archives passed integrity checks and contained
350 XML documents in total.

The current database contains 303 label rows and 426 label-product
links. These counts have not yet been reconciled document by document
against the 350 source XMLs and manifest rules.

### CMS NPPES

**Origin:** Centers for Medicare & Medicaid Services NPPES V2.

**Local artifact:** `data/raw/nppes/NPPES_Data_Dissemination_November_2026_V2.zip`

**Lineage:**

`NPPES npidata CSV → Entity Type 2 filter → valid NPI filter → pharmacy taxonomy selection → provider/taxonomy transformation → PostgreSQL`

| Transformed object | Current destination |
|---|---|
| Selected pharmacy organization | `nppes_providers` |
| Selected pharmacy taxonomy | `nppes_provider_taxonomies` |

The current pipeline uses the main NPIDATA CSV. The endpoint,
practice-location, and other-name CSVs are not part of the existing
transformation and loading lineage.

The database contains 112,753 providers and 187,237 taxonomy rows.
Internal uniqueness and relationship controls were inspected.
Full source-to-filtered-NPI reconciliation remains outstanding.

### RxNorm

**Planned origin:** NLM RxNorm release files and/or supported RxNorm APIs.

**Expected role:** Normalized drug concepts, ingredient/product
relationships, terminology identifiers, and cross-source mappings.

No local acquisition or database lineage exists at this assessment date.

The selected release type, licensing/access requirements, file
version, checksum, and transformation rules must be recorded before
loading.

### RxClass

**Planned origin:** NLM RxClass API.

**Expected role:** Drug class, class membership, relationship type,
class hierarchy, and relationship-source metadata linked to RxNorm
concepts.

No local API client, ETL module, API response snapshot, or database
lineage exists at this assessment date.

Every future retrieval should preserve retrieval date, API function,
query parameters, class type, relation source/version, response
status, and source attribution.

### Provenance Rules

1. Keep raw source archives immutable.
2. Record release identifier, acquisition date, file size, and SHA-256.
3. Distinguish raw source counts, transformed counts, and loaded counts.
4. Preserve rejected-record and filtering statistics.
5. Record the source and transformation policy for every derived table.
6. Do not interpret a count difference as data loss until source filters,
   deduplication, deletion manifests, and load policies are reconciled.
7. Keep the source-level register separate from the file-level archive
   register.

<!-- BEGIN PHARMACYOS DAILYMED SCOPE RECONCILIATION -->
## DailyMed Data Provenance and Reconciliation

**Assessment date:** 2026-12-16

### Source and processing lineage

1. Source archive: `data/raw/dailymed/dm_spl_daily_update_12112026.zip`.
2. The archive contains 350 nested category-specific ZIP archives.
3. The current extraction policy selects only `prescription` and `otc`.
4. Selected SPL XML documents are parsed by `transform_spl_xml()` in `src/etl/dailymed/transform.py`.
5. The transformation extracts the SPL `setId` root and preserves the source category and filename.
6. `load_dailymed_data()` in `src/etl/dailymed/load.py` loads the transformed records into PostgreSQL.

### Preserved label attributes

The transformed label record includes:

- `set_id`
- `document_id`
- `title`
- `published_date`
- `manufacturer`
- `category`
- `source_filename`
- NDC references
- Extracted ingredients

The PostgreSQL `public.dailymed_labels` table contains `set_id`, `category`, and `source_filename` fields.

### Persisted database evidence

| Category | Persisted label records |
|---|---:|
| OTC | 145 |
| Prescription | 158 |
| **Total** | **303** |

- Total label records: 303.
- Non-null category values: 303.
- Null category values: 0.
- Distinct persisted categories: 2.
- PostgreSQL transaction mode during verification: READ ONLY.

### Exclusion and limitation statement

The following source XML documents were inspected successfully but are not integrated by the current extraction allowlist:

- Animal: 4.
- Homeopathic: 41.
- Other: 2.
- Total excluded from current ETL scope: 47.

These records are not classified as parsing failures or unexplained database losses. They are explicitly outside the configured extraction scope.

The current reconciliation does not establish whether those excluded categories can be safely represented by the existing transformation, relational model, or downstream pharmaceutical workflows. Any future expansion requires a separate compatibility and data-quality assessment.
<!-- END PHARMACYOS DAILYMED SCOPE RECONCILIATION -->

<!-- BEGIN PHARMACYOS SOURCE INTEGRATION PROVENANCE -->
## Data Provenance — Verified Source Lineage

**Verification date:** 2026-12-16

This section records source identity, release, local acquisition artifact or API, processing scope, PostgreSQL destination and known limitations. Exact extraction timestamps are not backfilled where they were not preserved in the inspected records.

### FDA openFDA / NDC

- Origin: U.S. FDA openFDA NDC Directory.
- Local artifact: `data/raw/fda/drug-ndc-0001-of-0001.json.zip`.
- Source metadata date: 2026-12-11.
- SHA256: `8c29dc2fb576b08f17412981159757736c46dcd72f96463d6bf0614d0f0ee922`.
- Transform lineage: product records map to `products`; ingredient arrays expand into `drug_ingredients`; package records map to `product_packages`.
- Reconciliation: 136,485 unique product NDCs and 257,248 unique package NDCs; zero missing/extra keys in the inspected database snapshot.
- Limitation: four duplicate package NDC groups have conflicting marketing start dates; package-level marketing end date is not retained.

### DailyMed / SPL

- Origin: U.S. National Library of Medicine DailyMed.
- Local artifact: `data/raw/dailymed/dm_spl_daily_update_12112026.zip`.
- Release: 2026-12-11.
- SHA256: `94bb3b1fd9f2bc9bbbad17bdc5254de3c807b75ad5d4f9139e9c927bca50d519`.
- Processing: 350 nested archives validated and 350 XML documents parsed; configured category allowlist retains prescription and OTC.
- PostgreSQL lineage: `dailymed_labels`, `dailymed_label_products`, and shared `drug_ingredients`.
- Result: 303 labels, 426 label-product links and 218,460 DailyMed ingredient rows.
- Scope exclusion: 47 animal, homeopathic and other-category documents are outside the configured ETL scope.

### RxNorm

- Origin: U.S. National Library of Medicine RxNorm.
- Local artifact: `data/raw/rxnorm/RxNorm_full_prescribe_12072026.zip`.
- Release: Current Prescribable Content, 2026-12-07.
- Size: 75,153,777 bytes; MD5 `39d54c59bc981c02b063b8f053d0bcc4`; SHA256 `aed29ece757239fb5fab943ae4ac779576b781c13631b497ad0f370885389487`.
- Source files profiled: RXNCONSO, RXNREL, RXNSAT and NDC-related source assertions.
- PostgreSQL lineage: `rxnorm_concepts`, `rxnorm_atoms`, `rxnorm_relationships`, `rxnorm_attributes`, `rxnorm_ndc_crosswalk`, `rxnorm_fda_package_crosswalk`.
- Counts: 83,087 concepts; 248,232 atoms; 2,600,682 relationships; 3,391,518 attributes; 444,348 NDC crosswalk rows; 336,580 FDA package crosswalk rows.
- Matching policy: direct normalized NDC assertions from RxNorm/MTHSPL. Name-based candidates were not persisted as confirmed mappings.
- Limitation: direct NDC assertions do not prove full clinical equivalence.

### RxClass

- Origin: U.S. National Library of Medicine RxClass API.
- API base: `https://rxnav.nlm.nih.gov/REST/rxclass`.
- Retrieval date: 2026-12-16.
- Retrieval lineage: `allClasses.json`, relation-source version metadata and `class/byRxcui.json` for five stratified RxCUIs selected from the FDA crosswalk.
- PostgreSQL lineage: `rxclass_classes`, `rxclass_source_versions`, `rxclass_memberships`.
- Persisted counts: 22,667 class records; 10 source-version records; 327 membership rows.
- Sample scope: five of 13,362 distinct FDA-crosswalk RxCUIs; 16 distinct returned member RxCUIs; 102 distinct class memberships; seven relationship sources.
- Validation: independent read-only verification passed; zero orphan class references and zero duplicate natural membership keys.
- Important interpretation: RxClass can return related product or ingredient concepts in addition to the queried concept. `query_rxcui` and returned `member_rxcui` are therefore stored separately.
- Limitation: membership data is a stratified sample, not a full crosswalk-wide extraction. Relation-source versions are source-specific; an unavailable version is not inferred.

### CMS NPPES

- Origin: Centers for Medicare & Medicaid Services NPPES.
- Local artifact: `data/raw/nppes/NPPES_Data_Dissemination_November_2026_V2.zip`.
- Release: November 2026 V2; core data through 2026-11-02.
- Size: 1,130,479,129 bytes.
- SHA256: `c5a34fba9b2e04bcb87358a1e3f9f4bbfc79b49b71fb37b71f9de43570c18713`.
- Source scan: 9,891,116 `npidata` rows; Entity Type Code 2; valid 10-digit NPI; 12 pharmacy taxonomy codes; duplicate taxonomy rows collapsed and primary flag ORed.
- PostgreSQL lineage: `nppes_providers`, `nppes_provider_taxonomies`.
- Result: 112,753 providers and 187,237 taxonomy pairs.
- Reconciliation: zero source-only/database-only NPIs; zero missing/extra taxonomy pairs; zero primary-flag mismatches.
- Limitation: `endpoint`, `pl`, and `othername` datasets are not integrated. Local November archive predates the December 14, 2026 release listing.

### Provenance controls and limitations

- Source release identifiers and archive hashes are retained in `SOURCE_REGISTER.csv`.
- Transform scope and excluded categories are documented rather than silently treated as missing data.
- RxNorm direct NDC assertions and RxClass sampled memberships are distinct evidence types and must not be conflated.
- A PostgreSQL row count alone does not establish semantic completeness of every attribute.
- Exact extraction timestamps are not fabricated where no persisted timestamp is available.
<!-- END PHARMACYOS SOURCE INTEGRATION PROVENANCE -->
