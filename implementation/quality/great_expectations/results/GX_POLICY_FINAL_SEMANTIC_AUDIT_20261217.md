# PharmacyOS Great Expectations Policy Final Semantic Audit

Generated: 2026-12-17T16:09:21.461940+00:00

## Scope

- Policy file: `GX_CONTROL_POLICY_DESIGN_V5_20261217.csv`
- Baseline file: `GX_SOURCE_BASELINE_METRICS_20261217_155013.csv`
- Policy controls: 62
- Baseline metrics: 59
- Batch controls: 3

## Structural validation

Overall structural status: **PASS**

- [x] TOTAL_POLICY_CONTROLS_62
- [x] TOTAL_BASELINE_METRICS_59
- [x] UNIQUE_CONTROL_IDS
- [x] ALL_BASELINE_METRICS_MAPPED
- [x] NO_UNEXPECTED_BASELINE_MAPPINGS
- [x] NO_FAMILY_COMPATIBILITY_FAILURES
- [x] ALL_APPROVAL_STATES_VALID
- [x] NO_MANUAL_METRIC_REVIEW_FAMILY
- [x] BATCH_001_VOLUME_CONTROL
- [x] BATCH_002_COVERAGE_CONTROL
- [x] BATCH_003_SAMPLE_SCOPE_CONTROL

## Family compatibility results

- PASS: 62
- REVIEW: 0
- FAIL: 0

## Baseline mapping

- PASS: 59
- NOT_APPLICABLE: 3
- FAIL: 0

## Policy family inventory

- BATCH_VOLUME_DRIFT: 1
- COMPLETENESS_OR_PROPORTION: 9
- CROSS_SOURCE_COVERAGE: 7
- CROSS_SOURCE_ENTITY_CARDINALITY: 1
- DATA_QUALITY_EXCEPTION_MONITORING: 2
- DISTRIBUTION_DRIFT: 5
- DOMAIN_AND_METADATA_VALIDATION: 8
- METADATA_COMPLETENESS: 3
- SAMPLE_SCOPE_AND_METADATA: 5
- SOURCE_VOLUME: 21

## Items requiring semantic approval

The following items remain in REVIEW because their grain, reference population, severity, or acceptance policy is not approved.

### FDA_PRODUCT_ROWS

- Source: FDA
- Metric: `FDA_PRODUCT_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 136485
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### FDA_PRODUCT_NDC_COMPLETENESS_PCT

- Source: FDA
- Metric: `FDA_PRODUCT_NDC_COMPLETENESS_PCT`
- Policy family: `COMPLETENESS_OR_PROPORTION`
- Observed value: 100.0000
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### FDA_ACTIVE_PRODUCT_PCT

- Source: FDA
- Metric: `FDA_ACTIVE_PRODUCT_PCT`
- Policy family: `COMPLETENESS_OR_PROPORTION`
- Observed value: 100.0000
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### FDA_PACKAGE_ROWS

- Source: FDA
- Metric: `FDA_PACKAGE_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 257248
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### FDA_PACKAGE_NDC_COMPLETENESS_PCT

- Source: FDA
- Metric: `FDA_PACKAGE_NDC_COMPLETENESS_PCT`
- Policy family: `COMPLETENESS_OR_PROPORTION`
- Observed value: 100.0000
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### FDA_PRODUCTS_WITH_PACKAGES_PCT

- Source: FDA
- Metric: `FDA_PRODUCTS_WITH_PACKAGES_PCT`
- Policy family: `COMPLETENESS_OR_PROPORTION`
- Observed value: 99.7106
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### FDA_PACKAGES_PER_PRODUCT_P50

- Source: FDA
- Metric: `FDA_PACKAGES_PER_PRODUCT_P50`
- Policy family: `DISTRIBUTION_DRIFT`
- Observed value: 1
- Unit: packages_per_product
- Reason: Observation window, population grain, calculation method, and drift tolerance require approval.

### FDA_PACKAGES_PER_PRODUCT_P95

- Source: FDA
- Metric: `FDA_PACKAGES_PER_PRODUCT_P95`
- Policy family: `DISTRIBUTION_DRIFT`
- Observed value: 5
- Unit: packages_per_product
- Reason: Observation window, population grain, calculation method, and drift tolerance require approval.

### FDA_INGREDIENT_ROWS

- Source: FDA
- Metric: `FDA_INGREDIENT_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 218460
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### FDA_PRODUCTS_WITH_INGREDIENTS_PCT

- Source: FDA
- Metric: `FDA_PRODUCTS_WITH_INGREDIENTS_PCT`
- Policy family: `COMPLETENESS_OR_PROPORTION`
- Observed value: 98.1199
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### FDA_INTERMEDIATE_PRODUCT_PACKAGE_ROWS

- Source: FDA
- Metric: `FDA_INTERMEDIATE_PRODUCT_PACKAGE_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 257248
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### DAILYMED_LABEL_ROWS

- Source: DAILYMED
- Metric: `DAILYMED_LABEL_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 303
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### DAILYMED_MISSING_TITLES

- Source: DAILYMED
- Metric: `DAILYMED_MISSING_TITLES`
- Policy family: `DATA_QUALITY_EXCEPTION_MONITORING`
- Observed value: 19
- Unit: rows
- Reason: Known exceptions, business impact, severity, and PASS/REVIEW/FAIL policy require approval.

### DAILYMED_TITLE_COMPLETENESS_PCT

- Source: DAILYMED
- Metric: `DAILYMED_TITLE_COMPLETENESS_PCT`
- Policy family: `COMPLETENESS_OR_PROPORTION`
- Observed value: 93.7294
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### DAILYMED_LABEL_PRODUCT_ROWS

- Source: DAILYMED
- Metric: `DAILYMED_LABEL_PRODUCT_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 426
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### DAILYMED_LABEL_LINK_COVERAGE_PCT

- Source: DAILYMED
- Metric: `DAILYMED_LABEL_LINK_COVERAGE_PCT`
- Policy family: `CROSS_SOURCE_COVERAGE`
- Observed value: 98.0198
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### DAILYMED_PRODUCT_ID_RESOLUTION_PCT

- Source: DAILYMED
- Metric: `DAILYMED_PRODUCT_ID_RESOLUTION_PCT`
- Policy family: `CROSS_SOURCE_COVERAGE`
- Observed value: 100.0000
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### DAILYMED_NDC_COMPARABLE_ROWS

- Source: DAILYMED
- Metric: `DAILYMED_NDC_COMPARABLE_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 426
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### DAILYMED_NORMALIZED_NDC_MATCH_PCT

- Source: DAILYMED
- Metric: `DAILYMED_NORMALIZED_NDC_MATCH_PCT`
- Policy family: `CROSS_SOURCE_COVERAGE`
- Observed value: 100.0000
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### DAILYMED_INTERMEDIATE_LABEL_PRODUCT_ROWS

- Source: DAILYMED
- Metric: `DAILYMED_INTERMEDIATE_LABEL_PRODUCT_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 426
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### RXNORM_CONCEPT_ROWS

- Source: RXNORM
- Metric: `RXNORM_CONCEPT_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 83087
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### RXNORM_ATOM_ROWS

- Source: RXNORM
- Metric: `RXNORM_ATOM_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 248232
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### RXNORM_ATTRIBUTE_ROWS

- Source: RXNORM
- Metric: `RXNORM_ATTRIBUTE_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 3391518
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### RXNORM_RELATIONSHIP_ROWS

- Source: RXNORM
- Metric: `RXNORM_RELATIONSHIP_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 2600682
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### RXNORM_NDC_CROSSWALK_ROWS

- Source: RXNORM
- Metric: `RXNORM_NDC_CROSSWALK_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 444348
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### RXNORM_NDC_NORMALIZATION_COMPLETENESS_PCT

- Source: RXNORM
- Metric: `RXNORM_NDC_NORMALIZATION_COMPLETENESS_PCT`
- Policy family: `COMPLETENESS_OR_PROPORTION`
- Observed value: 100.0000
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### RXNORM_NDC_CROSSWALK_CONCEPT_COVERAGE_PCT

- Source: RXNORM
- Metric: `RXNORM_NDC_CROSSWALK_CONCEPT_COVERAGE_PCT`
- Policy family: `CROSS_SOURCE_COVERAGE`
- Observed value: 21.0382
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### RXNORM_FDA_PACKAGE_CROSSWALK_ROWS

- Source: RXNORM
- Metric: `RXNORM_FDA_PACKAGE_CROSSWALK_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 336580
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### RXNORM_FDA_PACKAGES_REPRESENTED

- Source: RXNORM
- Metric: `RXNORM_FDA_PACKAGES_REPRESENTED`
- Policy family: `CROSS_SOURCE_COVERAGE`
- Observed value: 164965
- Unit: distinct_packages
- Reason: Confirm package_id grain, denominator uniqueness, and the crosswalk's represented population.

### RXNORM_PACKAGE_CROSSWALK_DISTINCT_CONCEPTS

- Source: RXNORM
- Metric: `RXNORM_PACKAGE_CROSSWALK_DISTINCT_CONCEPTS`
- Policy family: `CROSS_SOURCE_ENTITY_CARDINALITY`
- Observed value: 13362
- Unit: distinct_rxcui
- Reason: The intended RxNorm concept reference population must be defined before converting cardinality into coverage.

### RXNORM_INTERMEDIATE_MATCH_ROWS

- Source: RXNORM
- Metric: `RXNORM_INTERMEDIATE_MATCH_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 336580
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### RXNORM_INTERMEDIATE_CROSSWALK_COVERAGE_PCT

- Source: RXNORM
- Metric: `RXNORM_INTERMEDIATE_CROSSWALK_COVERAGE_PCT`
- Policy family: `CROSS_SOURCE_COVERAGE`
- Observed value: 100.0000
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### RXCLASS_CLASS_ROWS

- Source: RXCLASS
- Metric: `RXCLASS_CLASS_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 22667
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### RXCLASS_DISTINCT_CLASS_TYPES

- Source: RXCLASS
- Metric: `RXCLASS_DISTINCT_CLASS_TYPES`
- Policy family: `DOMAIN_AND_METADATA_VALIDATION`
- Observed value: 13
- Unit: distinct_class_types
- Reason: Allowed domain values, authoritative reference, and category exception handling require approval.

### RXCLASS_MEMBERSHIP_ROWS

- Source: RXCLASS
- Metric: `RXCLASS_MEMBERSHIP_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 327
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### RXCLASS_DISTINCT_QUERY_RXCUIS

- Source: RXCLASS
- Metric: `RXCLASS_DISTINCT_QUERY_RXCUIS`
- Policy family: `SAMPLE_SCOPE_AND_METADATA`
- Observed value: 5
- Unit: distinct_rxcui
- Reason: The sample manifest and source-version expectations require approval.

### RXCLASS_DISTINCT_MEMBER_RXCUIS

- Source: RXCLASS
- Metric: `RXCLASS_DISTINCT_MEMBER_RXCUIS`
- Policy family: `SAMPLE_SCOPE_AND_METADATA`
- Observed value: 16
- Unit: distinct_rxcui
- Reason: The sample manifest and source-version expectations require approval.

### RXCLASS_SAMPLE_SCOPE_COUNT

- Source: RXCLASS
- Metric: `RXCLASS_SAMPLE_SCOPE_COUNT`
- Policy family: `SAMPLE_SCOPE_AND_METADATA`
- Observed value: 1
- Unit: distinct_scopes
- Reason: The sample manifest and source-version expectations require approval.

### RXCLASS_MISSING_SAMPLE_SCOPE_ROWS

- Source: RXCLASS
- Metric: `RXCLASS_MISSING_SAMPLE_SCOPE_ROWS`
- Policy family: `METADATA_COMPLETENESS`
- Observed value: 0
- Unit: rows
- Reason: Required metadata fields, accepted exceptions, and severity must be approved.

### RXCLASS_MISSING_SOURCE_VERSION_ROWS

- Source: RXCLASS
- Metric: `RXCLASS_MISSING_SOURCE_VERSION_ROWS`
- Policy family: `METADATA_COMPLETENESS`
- Observed value: 0
- Unit: rows
- Reason: Required metadata fields, accepted exceptions, and severity must be approved.

### RXCLASS_MISSING_VERSION_STATUS_ROWS

- Source: RXCLASS
- Metric: `RXCLASS_MISSING_VERSION_STATUS_ROWS`
- Policy family: `METADATA_COMPLETENESS`
- Observed value: 0
- Unit: rows
- Reason: Required metadata fields, accepted exceptions, and severity must be approved.

### RXCLASS_SOURCE_VERSION_ROWS

- Source: RXCLASS
- Metric: `RXCLASS_SOURCE_VERSION_ROWS`
- Policy family: `DOMAIN_AND_METADATA_VALIDATION`
- Observed value: 10
- Unit: rows
- Reason: Allowed domain values, authoritative reference, and category exception handling require approval.

### RXCLASS_DISTINCT_SOURCE_VERSIONS

- Source: RXCLASS
- Metric: `RXCLASS_DISTINCT_SOURCE_VERSIONS`
- Policy family: `DOMAIN_AND_METADATA_VALIDATION`
- Observed value: 7
- Unit: versions
- Reason: Allowed domain values, authoritative reference, and category exception handling require approval.

### RXCLASS_INTERMEDIATE_MEMBERSHIP_ROWS

- Source: RXCLASS
- Metric: `RXCLASS_INTERMEDIATE_MEMBERSHIP_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 327
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### NPPES_PROVIDER_ROWS

- Source: NPPES
- Metric: `NPPES_PROVIDER_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 112753
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### NPPES_UNIQUE_NPI_ROWS

- Source: NPPES
- Metric: `NPPES_UNIQUE_NPI_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 112753
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### NPPES_TAXONOMY_ROWS

- Source: NPPES
- Metric: `NPPES_TAXONOMY_ROWS`
- Policy family: `SOURCE_VOLUME`
- Observed value: 187237
- Unit: rows
- Reason: Confirm relation grain, refresh cadence, and drift policy.

### NPPES_PROVIDERS_WITH_TAXONOMY_PCT

- Source: NPPES
- Metric: `NPPES_PROVIDERS_WITH_TAXONOMY_PCT`
- Policy family: `COMPLETENESS_OR_PROPORTION`
- Observed value: 100.0000
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### NPPES_PROVIDERS_WITH_PRIMARY_TAXONOMY_PCT

- Source: NPPES
- Metric: `NPPES_PROVIDERS_WITH_PRIMARY_TAXONOMY_PCT`
- Policy family: `COMPLETENESS_OR_PROPORTION`
- Observed value: 97.9575
- Unit: percent
- Reason: Entity grain, denominator population, minimum sample size, and acceptance tolerance still require approval.

### NPPES_TAXONOMY_CODES

- Source: NPPES
- Metric: `NPPES_TAXONOMY_CODES`
- Policy family: `DOMAIN_AND_METADATA_VALIDATION`
- Observed value: 12
- Unit: distinct_codes
- Reason: Allowed domain values, authoritative reference, and category exception handling require approval.

### NPPES_PROVIDERS_WITHOUT_PRIMARY_TAXONOMY

- Source: NPPES
- Metric: `NPPES_PROVIDERS_WITHOUT_PRIMARY_TAXONOMY`
- Policy family: `DATA_QUALITY_EXCEPTION_MONITORING`
- Observed value: 2303
- Unit: providers
- Reason: Known exceptions, business impact, severity, and PASS/REVIEW/FAIL policy require approval.

### NPPES_AVG_TAXONOMIES_PER_PROVIDER

- Source: NPPES
- Metric: `NPPES_AVG_TAXONOMIES_PER_PROVIDER`
- Policy family: `DISTRIBUTION_DRIFT`
- Observed value: 1.6605943966014208
- Unit: taxonomies_per_provider
- Reason: Observation window, population grain, calculation method, and drift tolerance require approval.

### NPPES_TAXONOMIES_PER_PROVIDER_P50

- Source: NPPES
- Metric: `NPPES_TAXONOMIES_PER_PROVIDER_P50`
- Policy family: `DISTRIBUTION_DRIFT`
- Observed value: 2
- Unit: taxonomies_per_provider
- Reason: Observation window, population grain, calculation method, and drift tolerance require approval.

### NPPES_TAXONOMIES_PER_PROVIDER_P95

- Source: NPPES
- Metric: `NPPES_TAXONOMIES_PER_PROVIDER_P95`
- Policy family: `DISTRIBUTION_DRIFT`
- Observed value: 3
- Unit: taxonomies_per_provider
- Reason: Observation window, population grain, calculation method, and drift tolerance require approval.

### RXNORM_PACKAGE_MATCH_STATUS_DIRECT_SOURCE_NDC_ASSERTION

- Source: RXNORM
- Metric: `RXNORM_PACKAGE_MATCH_STATUS_DIRECT_SOURCE_NDC_ASSERTION`
- Policy family: `DOMAIN_AND_METADATA_VALIDATION`
- Observed value: 336580
- Unit: rows
- Reason: Allowed domain values, authoritative reference, and category exception handling require approval.

### RXCLASS_SAMPLE_SCOPE_FDA_CROSSWALK_STRATIFIED_SAMPLE_5

- Source: RXCLASS
- Metric: `RXCLASS_SAMPLE_SCOPE_FDA_CROSSWALK_STRATIFIED_SAMPLE_5`
- Policy family: `SAMPLE_SCOPE_AND_METADATA`
- Observed value: 327
- Unit: rows
- Reason: The sample manifest and source-version expectations require approval.

### RXCLASS_VERSION_STATUS_NOT_APPLICABLE

- Source: RXCLASS
- Metric: `RXCLASS_VERSION_STATUS_NOT_APPLICABLE`
- Policy family: `DOMAIN_AND_METADATA_VALIDATION`
- Observed value: 31
- Unit: rows
- Reason: Allowed domain values, authoritative reference, and category exception handling require approval.

### RXCLASS_VERSION_STATUS_PUBLISHED

- Source: RXCLASS
- Metric: `RXCLASS_VERSION_STATUS_PUBLISHED`
- Policy family: `DOMAIN_AND_METADATA_VALIDATION`
- Observed value: 296
- Unit: rows
- Reason: Allowed domain values, authoritative reference, and category exception handling require approval.

### NPPES_ENTITY_TYPE_2

- Source: NPPES
- Metric: `NPPES_ENTITY_TYPE_2`
- Policy family: `DOMAIN_AND_METADATA_VALIDATION`
- Observed value: 112753
- Unit: providers
- Reason: Allowed domain values, authoritative reference, and category exception handling require approval.

### GX-BATCH-001

- Source: RXNORM
- Metric: `table_row_count`
- Policy family: `BATCH_VOLUME_DRIFT`
- Observed value:
- Unit:
- Reason: Historical baseline, minimum volume, and allowed drift tolerance require approval.

### GX-BATCH-002

- Source: DAILYMED
- Metric: `cross_source_coverage`
- Policy family: `CROSS_SOURCE_COVERAGE`
- Observed value:
- Unit:
- Reason: The asset grain, join definition, numerator, denominator, and acceptance policy remain pending.

### GX-BATCH-003

- Source: RXCLASS
- Metric: `sample_scope_and_version_metadata`
- Policy family: `SAMPLE_SCOPE_AND_METADATA`
- Observed value:
- Unit:
- Reason: The sample manifest and source-version expectations require approval.

## Approval and execution state

- Thresholds: PENDING_APPROVAL
- Policy status: DESIGN_ONLY
- Execution status: NOT_IMPLEMENTED
- Great Expectations catalog activation: NOT AUTHORIZED
- Database changes: NONE

## Interpretation

This audit validates baseline mapping and policy-family compatibility. It does not approve thresholds, business severity, entity grains, or production execution. Semantic REVIEW items must be resolved through documented approval before expectation suites are activated.
