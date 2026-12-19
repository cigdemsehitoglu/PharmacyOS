

<!-- PHARMACYOS_INTEGRATION_PLAN_FINAL_2026_12_16 -->

## Consolidated Source Integration Readiness Plan
**Assessment baseline: 16 December 2026**

### Current Position

Initial discovery and metadata inspection has been completed for
FDA NDC, DailyMed SPL, CMS NPPES, RxNorm, and RxClass.

FDA, DailyMed, and NPPES have local archives and existing ETL modules.
RxNorm is a planned terminology source. RxClass is a planned
API-based drug-class source.

### Priority 1 — Reconcile the File-Level Archive Registry

**Status: REQUIRED**

Compare `data/raw/source_registry.csv` with the actual files under
`data/raw/`.

Specific known issues:
- FDA is present locally although the older registry describes
  its download status as unconfirmed.
- The local DailyMed daily update does not match the six older
  part-file entries in the previous register.
- The local November 2026 NPPES V2 archive exists although an older
  registry entry describes NPPES as not downloaded.

Do not delete historical entries without preserving their meaning.
Record current filenames, sizes, SHA-256 values, release identifiers,
and validation statuses.

### Priority 2 — DailyMed Record-Level Reconciliation

**Status: REQUIRED**

1. Map each of the 350 source SPL XML documents to its set ID.
2. Compare source set IDs with `dailymed_labels.set_id`.
3. Inspect the 350 added-manifest entries and 396 deleted-manifest entries.
4. Identify the effect of deleted and replaced SPL documents.
5. Compare transformed and loaded label-product relationships.
6. Explain the current 303-label and 426-link database snapshot.
7. Record expected exclusions and rejected XML documents explicitly.

Exit criteria: a reproducible source-to-database reconciliation with
documented additions, deletions, exclusions, and unmatched identifiers.

### Priority 3 — NPPES Filtered Source Reconciliation

**Status: REQUIRED**

1. Reprocess the main NPIDATA CSV in streaming mode using the exact
   existing Entity Type 2, valid NPI, and 12-code pharmacy taxonomy
   rules in a read-only validation workflow.
2. Compare the resulting selected NPI set with the 112,753 stored NPIs.
3. Reconcile the 187,237 NPI-taxonomy pairs.
4. Quantify excluded records by filter reason.
5. Independently validate the two primary-taxonomy handling rules.
6. Decide whether endpoint, practice-location, and other-name datasets
   are required for the project's intended use.
7. Review the newer CMS V2 release listed on December 14, 2026 and
   decide whether to replace the local November snapshot.

Exit criteria: filtered source NPI and taxonomy key reconciliation,
with explicit accepted and rejected record counts.

### Priority 4 — FDA Duplicate Package Policy

**Status: REVIEW REQUIRED**

1. Review the four repeated package NDC groups.
2. Confirm the meaning and chronology of the conflicting
   marketing start dates.
3. Decide whether to retain the first, latest, or source-versioned
   variants.
4. Decide whether package-level marketing end date should be retained.
5. Add a regression test for the chosen rule.

Do not silently change the transformation policy before its intended
semantics are documented.

### Priority 5 — RxNorm Acquisition and Integration Design

**Status: PLANNED — NOT STARTED**

1. Confirm the project use case: normalized concept identifiers,
   ingredient/product crosswalks, or prescribable drug content.
2. Choose Full Monthly Release versus Current Prescribable Content.
3. Review the license and access conditions for the selected release.
4. Record the selected release identifier and checksum.
5. Design staging, concept, terminology-relationship, and mapping tables.
6. Add `rxnorm` to common ETL configuration only after the design
   and acquisition decision are approved.
7. Build extraction, transformation, loading, and validation tests.

### Priority 6 — RxClass API Integration Design

**Status: PLANNED — NOT STARTED**

1. Choose required class sources and relationship types.
2. Define API functions and query strategy.
3. Capture API response metadata and relationship source/version.
4. Define request limits, retry, timeout, and error-handling policy.
5. Design drug-class, class-member, and relationship tables.
6. Add a dedicated API client and tests.
7. Preserve source attribution for every relationship.

### Priority 7 — Source Integration Validation and Release

**Status: FUTURE**

1. Finalize source-level and file-level registers.
2. Add repeatable archive-integrity and metadata tests.
3. Add source-to-stage and stage-to-database reconciliation controls.
4. Record source record counts, transformed counts, rejected counts,
   and loaded counts for every run.
5. Document known data coverage limitations.
6. Update technical documentation and portfolio release notes.

### Governance Boundary

This plan is a source-integration readiness plan only. It does not
close Advanced Data Quality or authorize Pharmaceutical Intelligence
Research. That phase remains PLANNED — NOT STARTED pending the
documented handoff and explicit approval.

<!-- BEGIN PHARMACYOS DAILYMED SCOPE RECONCILIATION -->
## DailyMed Integration Scope Decision — 2026-12-16

### Current status

**Status:** Reconciled within current ETL scope.
**Full archive coverage:** Not achieved.
**ETL changes:** None authorized or performed by this assessment.
**Database changes:** None performed.
**Research phase:** Not started.

### Approved current scope

Retain the existing extraction allowlist:

`TARGET_CATEGORIES = {"prescription", "otc"}`

The current 303 records reconcile one-to-one with the 303 selected source XML documents:

- Prescription: 158/158.
- OTC: 145/145.
- Unmatched selected documents: 0.
- Database-only identifiers: 0.
- XML parsing errors: 0.

### Explicitly excluded source categories

| Category | Documents | Current decision |
|---|---:|---|
| Animal | 4 | Not integrated; future scope review |
| Homeopathic | 41 | Not integrated; future scope review |
| Other | 2 | Not integrated; future scope review |

These 47 records must remain visible in source inventory and provenance documentation. They must not be described as fully integrated or silently treated as ETL failures.

### Conditions for any future scope expansion

Before adding excluded categories:

1. Review representative XML structures and category-specific content.
2. Confirm pharmaceutical and operational relevance.
3. Check transformation compatibility, including set identifiers, ingredients, NDCs and document metadata.
4. Review database constraints, relationships and category semantics.
5. Define acceptance criteria and source-to-database reconciliation tests.
6. Approve the proposed scope change before modifying the extraction allowlist or executing ETL.
7. Validate the resulting data quality and update provenance documentation.

### Governance

This assessment does not close the entire Advanced Data Quality workstream. It records the DailyMed source-scope reconciliation only.

Pharmaceutical Intelligence Research remains PLANNED — NOT STARTED pending completion of Advanced Data Quality and the required explicit approval.
<!-- END PHARMACYOS DAILYMED SCOPE RECONCILIATION -->

<!-- BEGIN PHARMACYOS SOURCE INTEGRATION COMPLETION ASSESSMENT -->
## Data Source Integration & Expansion — Completion Assessment

**Assessment date:** 2026-12-16

### Completed integrations

1. **FDA openFDA / NDC:** product, ingredient and package data integrated; unique product/package key reconciliation passed.
2. **DailyMed / SPL:** archive and XML validation completed; prescription/OTC scope loaded and reconciled.
3. **RxNorm:** Current Prescribable Content release profiled; six PostgreSQL tables loaded and independently verified; direct NDC crosswalk persisted.
4. **RxClass:** complete retrieved class catalogue and ten relation-source version records persisted; five-RxCUI membership sample independently verified.
5. **CMS NPPES:** pharmacy organization subset integrated; filtered provider and taxonomy source reconciliation passed.

### Controlled PostgreSQL destinations

- FDA: `products`, `drug_ingredients`, `product_packages`.
- DailyMed: `dailymed_labels`, `dailymed_label_products`, shared `drug_ingredients`.
- RxNorm: `rxnorm_concepts`, `rxnorm_atoms`, `rxnorm_relationships`, `rxnorm_attributes`, `rxnorm_ndc_crosswalk`, `rxnorm_fda_package_crosswalk`.
- RxClass: `rxclass_classes`, `rxclass_source_versions`, `rxclass_memberships`.
- CMS NPPES: `nppes_providers`, `nppes_provider_taxonomies`.

### Remaining limitations and follow-up work

- FDA duplicate package-date conflicts and omitted package-level marketing end date remain documented.
- DailyMed animal, homeopathic and other categories remain outside configured ETL scope.
- RxNorm direct NDC assertions are not a complete clinical-equivalence model.
- RxClass membership coverage is five sampled RxCUIs out of 13,362 distinct FDA-crosswalk RxCUIs; full membership retrieval is not claimed.
- CMS NPPES endpoint, pl and othername datasets are not integrated; refresh assessment for the December 2026 release remains pending.
- Dedicated reusable `src/etl/rxnorm` and `src/etl/rxclass` modules have not been established; the verified integrations were executed through controlled notebook workflows.

### Workstream status

**Data Source Integration & Expansion: CORE INTEGRATION COMPLETE — DOCUMENTED SCOPE AND LIMITATIONS.**

The five named sources have verified PostgreSQL destinations within their explicitly stated scopes. This status does not imply complete ingestion of every provider dataset or full RxClass membership coverage.

Advanced Data Quality remains a separate workstream. Pharmaceutical Intelligence Research remains **PLANNED — NOT STARTED**. No transition is authorized by this documentation update.
<!-- END PHARMACYOS SOURCE INTEGRATION COMPLETION ASSESSMENT -->
