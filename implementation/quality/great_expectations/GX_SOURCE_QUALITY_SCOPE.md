# PharmacyOS Great Expectations Source Quality Scope

Document generated: 2026-12-17T15:54:00.292452+00:00

## 1. Purpose

This document defines the proposed source-level measurement scope for Great Expectations in PharmacyOS. It separates observed baseline measurements from acceptance thresholds and execution policies.

## 2. Current implementation status

- Baseline extraction: COMPLETE
- Baseline consistency review: PASS
- Baseline metrics: 59
- Threshold approval matrix: 62 rows
- Threshold approval: PENDING
- Source-specific expectation suites: NOT IMPLEMENTED
- Validation Definitions: NOT IMPLEMENTED for the proposed source suites
- Checkpoints: NOT IMPLEMENTED for the proposed source suites
- Database changes: NONE

The existing expectation catalog must remain DESIGN_ONLY until acceptance policies are approved and the corresponding suites are implemented and tested.

## 3. Source scope

### FDA

FDA product, package, ingredient, and product-package relationship measurements.

**Proposed suite:** pharmacyos_fda_source_baseline

**Baseline metric count:** 11

**Metric inventory:**

- `FDA_PRODUCT_ROWS` — 136485 rows
- `FDA_PRODUCT_NDC_COMPLETENESS_PCT` — 100.0000 percent
- `FDA_ACTIVE_PRODUCT_PCT` — 100.0000 percent
- `FDA_PACKAGE_ROWS` — 257248 rows
- `FDA_PACKAGE_NDC_COMPLETENESS_PCT` — 100.0000 percent
- `FDA_PRODUCTS_WITH_PACKAGES_PCT` — 99.7106 percent
- `FDA_PACKAGES_PER_PRODUCT_P50` — 1 packages_per_product
- `FDA_PACKAGES_PER_PRODUCT_P95` — 5 packages_per_product
- `FDA_INGREDIENT_ROWS` — 218460 rows
- `FDA_PRODUCTS_WITH_INGREDIENTS_PCT` — 98.1199 percent
- `FDA_INTERMEDIATE_PRODUCT_PACKAGE_ROWS` — 257248 rows

**Grain considerations:**

Metric-specific grains include product, package, ingredient record, and product-level package distribution. Confirm the exact grain for each expectation before implementation.

**Known limitations:**

Observed product/package/ingredient volumes are dated snapshots. Ingredient row counts must not be interpreted as unique ingredient entities without a separate identity rule.

### DAILYMED

DailyMed label metadata, label-product links, NDC comparability, and product-resolution measurements.

**Proposed suite:** pharmacyos_dailymed_source_baseline

**Baseline metric count:** 9

**Metric inventory:**

- `DAILYMED_LABEL_ROWS` — 303 rows
- `DAILYMED_MISSING_TITLES` — 19 rows
- `DAILYMED_TITLE_COMPLETENESS_PCT` — 93.7294 percent
- `DAILYMED_LABEL_PRODUCT_ROWS` — 426 rows
- `DAILYMED_LABEL_LINK_COVERAGE_PCT` — 98.0198 percent
- `DAILYMED_PRODUCT_ID_RESOLUTION_PCT` — 100.0000 percent
- `DAILYMED_NDC_COMPARABLE_ROWS` — 426 rows
- `DAILYMED_NORMALIZED_NDC_MATCH_PCT` — 100.0000 percent
- `DAILYMED_INTERMEDIATE_LABEL_PRODUCT_ROWS` — 426 rows

**Grain considerations:**

Metric-specific grains include label, label-product link, and comparable NDC pair. Coverage denominators must remain explicit.

**Known limitations:**

The current baseline contains 19 labels with missing titles. This is a known review condition, not an automatically approved failure threshold.

### RXNORM

RxNorm terminology volumes, NDC crosswalk completeness, concept coverage, and FDA package crosswalk measurements.

**Proposed suite:** pharmacyos_rxnorm_source_baseline

**Baseline metric count:** 13

**Metric inventory:**

- `RXNORM_CONCEPT_ROWS` — 83087 rows
- `RXNORM_ATOM_ROWS` — 248232 rows
- `RXNORM_ATTRIBUTE_ROWS` — 3391518 rows
- `RXNORM_RELATIONSHIP_ROWS` — 2600682 rows
- `RXNORM_NDC_CROSSWALK_ROWS` — 444348 rows
- `RXNORM_NDC_NORMALIZATION_COMPLETENESS_PCT` — 100.0000 percent
- `RXNORM_NDC_CROSSWALK_CONCEPT_COVERAGE_PCT` — 21.0382 percent
- `RXNORM_FDA_PACKAGE_CROSSWALK_ROWS` — 336580 rows
- `RXNORM_FDA_PACKAGES_REPRESENTED` — 164965 distinct_packages
- `RXNORM_PACKAGE_CROSSWALK_DISTINCT_CONCEPTS` — 13362 distinct_rxcui
- `RXNORM_INTERMEDIATE_MATCH_ROWS` — 336580 rows
- `RXNORM_INTERMEDIATE_CROSSWALK_COVERAGE_PCT` — 100.0000 percent
- `RXNORM_PACKAGE_MATCH_STATUS_DIRECT_SOURCE_NDC_ASSERTION` — 336580 rows

**Grain considerations:**

Metric-specific grains include concept, atom, attribute, relationship, NDC assertion, and FDA package crosswalk. The package crosswalk uses rxnorm_rxcui as its concept field.

**Known limitations:**

Historical row counts have varied slightly between dated snapshots. Retain measurement timestamps and investigate drift rather than assuming that every difference is a defect.

### RXCLASS

RxClass class and membership volumes, query/member RXCUI coverage, sample scope, and source-version metadata.

**Proposed suite:** pharmacyos_rxclass_source_baseline

**Baseline metric count:** 15

**Metric inventory:**

- `RXCLASS_CLASS_ROWS` — 22667 rows
- `RXCLASS_DISTINCT_CLASS_TYPES` — 13 distinct_class_types
- `RXCLASS_MEMBERSHIP_ROWS` — 327 rows
- `RXCLASS_DISTINCT_QUERY_RXCUIS` — 5 distinct_rxcui
- `RXCLASS_DISTINCT_MEMBER_RXCUIS` — 16 distinct_rxcui
- `RXCLASS_SAMPLE_SCOPE_COUNT` — 1 distinct_scopes
- `RXCLASS_MISSING_SAMPLE_SCOPE_ROWS` — 0 rows
- `RXCLASS_MISSING_SOURCE_VERSION_ROWS` — 0 rows
- `RXCLASS_MISSING_VERSION_STATUS_ROWS` — 0 rows
- `RXCLASS_SOURCE_VERSION_ROWS` — 10 rows
- `RXCLASS_DISTINCT_SOURCE_VERSIONS` — 7 versions
- `RXCLASS_INTERMEDIATE_MEMBERSHIP_ROWS` — 327 rows
- `RXCLASS_SAMPLE_SCOPE_FDA_CROSSWALK_STRATIFIED_SAMPLE_5` — 327 rows
- `RXCLASS_VERSION_STATUS_NOT_APPLICABLE` — 31 rows
- `RXCLASS_VERSION_STATUS_PUBLISHED` — 296 rows

**Grain considerations:**

Metric-specific grains include class, membership, query RXCUI, member RXCUI, and source-version record. The current membership dataset is a stratified sample, not complete terminology coverage.

**Known limitations:**

The current sample represents five distinct query RXCUIs. It does not establish full coverage of the broader RxNorm concept population. Ten source-version records are present in the baseline.

### NPPES

NPPES provider and taxonomy volumes, provider-taxonomy coverage, primary taxonomy indicators, and taxonomy distribution.

**Proposed suite:** pharmacyos_nppes_source_baseline

**Baseline metric count:** 11

**Metric inventory:**

- `NPPES_PROVIDER_ROWS` — 112753 rows
- `NPPES_UNIQUE_NPI_ROWS` — 112753 rows
- `NPPES_TAXONOMY_ROWS` — 187237 rows
- `NPPES_PROVIDERS_WITH_TAXONOMY_PCT` — 100.0000 percent
- `NPPES_PROVIDERS_WITH_PRIMARY_TAXONOMY_PCT` — 97.9575 percent
- `NPPES_TAXONOMY_CODES` — 12 distinct_codes
- `NPPES_PROVIDERS_WITHOUT_PRIMARY_TAXONOMY` — 2303 providers
- `NPPES_AVG_TAXONOMIES_PER_PROVIDER` — 1.6605943966014208 taxonomies_per_provider
- `NPPES_TAXONOMIES_PER_PROVIDER_P50` — 2 taxonomies_per_provider
- `NPPES_TAXONOMIES_PER_PROVIDER_P95` — 3 taxonomies_per_provider
- `NPPES_ENTITY_TYPE_2` — 112753 providers

**Grain considerations:**

Metric-specific grains include provider NPI, provider-taxonomy association, and taxonomy code. Providers without a primary taxonomy must not be assigned one by inference.

**Known limitations:**

The current baseline identifies 2,303 providers without a primary taxonomy among the relevant taxonomy associations. Do not infer a primary taxonomy for these providers.

## 4. Existing batch-level catalog controls

| Control | Asset | Current policy status |
|---|---|---|
| GX-BATCH-001 | `intermediate.int_rxnorm_package_match` | Baseline bounds pending approval |
| GX-BATCH-002 | `intermediate.int_dailymed_label_product` | Coverage definition and policy pending approval |
| GX-BATCH-003 | `intermediate.int_rxclass_membership` | Sample scope and version policy pending approval |

## 5. Ownership boundaries

- PostgreSQL: physical database constraints and referential integrity.
- Soda: source-level contracts and source monitoring.
- dbt: transformed-model keys, not-null rules, relationships, and SQL invariants.
- Great Expectations: batch-level volume drift, distribution monitoring, and cross-source analytical acceptance criteria.
- pytest: Python transformation and matching logic.

Great Expectations must not duplicate checks owned by Soda or dbt without a documented cross-layer reason.

## 6. Threshold approval requirements

Before activating any expectation, document and approve:

1. Metric definition and entity grain.
2. Numerator and denominator, where applicable.
3. Baseline reference and measurement timestamp.
4. Minimum sample size or volume requirements.
5. Allowed variation or tolerance.
6. Warning, review, and failure semantics.
7. Approval owner and effective date.
8. Behavior when a source is empty, unavailable, or partially loaded.
9. Whether the control is absolute, relative, or distribution-based.

A measured baseline value is not itself an acceptance threshold.

## 7. Baseline evidence

- Baseline file: `GX_SOURCE_BASELINE_METRICS_20261217_155013.csv`
- Baseline metrics: 59
- Review result: PASS
- Approval matrix: `GX_BASELINE_THRESHOLD_APPROVAL_MATRIX_20261217.csv`
- Approval matrix rows: 62
- Threshold status: {'PENDING_APPROVAL': 62}
- Execution status: {'NOT_IMPLEMENTED': 62}

## 8. Explicit exclusions

- No threshold values are approved by this document.
- No production checkpoint is activated by this document.
- No database schema or source data is modified.
- The RxClass sample is not represented as complete coverage.
- Empty operational tables are not treated as source-quality failures within this source baseline scope.

## 9. Next stage

Review the 62 approval-matrix rows, resolve any grain or metric definition questions, obtain explicit threshold-policy approval, then implement source suites and batch-level Validation Definitions and Checkpoints.
