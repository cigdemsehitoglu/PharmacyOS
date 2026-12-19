# PharmacyOS Core Deployment Preflight

- Timestamp: 2026-12-17T12:56:55.631921+03:00
- Database: pharmacyos
- PostgreSQL: 17.11
- Execution role: postgres
- Read-only: on

## Schema inventory

| Schema | Exists | Relations | Views |
|---|---:|---:|---:|
| core | True | 0 | 0 |
| intermediate | True | 4 | 4 |
| marts | True | 0 | 0 |
| staging | True | 21 | 21 |

## Reviewed relation counts

| Relation | Actual | Expected | Status |
|---|---:|---:|---|
| staging.stg_public__products | 136485 | 136485 | PASS |
| staging.stg_public__product_packages | 257248 | 257248 | PASS |
| staging.stg_public__dailymed_labels | 303 | 303 | PASS |
| staging.stg_public__rxnorm_concepts | 83087 | 83087 | PASS |
| staging.stg_public__rxnorm_atoms | 248232 | 248232 | PASS |
| staging.stg_public__rxnorm_attributes | 3391518 | 3391528 | REVIEW |
| staging.stg_public__nppes_providers | 112753 | 112753 | PASS |
| staging.stg_public__nppes_provider_taxonomies | 187237 | 187237 | PASS |
| intermediate.int_product_package | 257248 | 257248 | PASS |
| intermediate.int_dailymed_label_product | 426 | 426 | PASS |
| intermediate.int_rxnorm_package_match | 336580 | 336580 | PASS |

## RXCUI parent coverage

- Package-RxNorm crosswalk: {'total_rows': 336580, 'null_rxcui_rows': 0, 'missing_concept_rows': 0}
- RxNorm atoms: {'total_rows': 248232, 'null_rxcui_rows': 0, 'missing_concept_rows': 0}
- RxNorm attributes: {'total_rows': 3391518, 'null_rxcui_rows': 0, 'missing_concept_rows': 0}

## DailyMed relationship coverage

- {'total_rows': 426, 'missing_labels': 0, 'missing_products': 0}
- `document_id_product_spl_id_status` columns found: 1

## Provider-taxonomy coverage and grain

- Parent coverage: {'total_rows': 187237, 'null_npi_rows': 0, 'null_taxonomy_code_rows': 0, 'missing_provider_rows': 0}
- Composite grain: {'total_rows': 187237, 'distinct_pairs': 187237, 'null_pairs': 0}
- Duplicate `(npi, taxonomy_code)` groups: 0

## Public source baseline

- Public tables: 21
- Public views: 0

## Check results

| Check | Result |
|---|---|
| DATABASE_IS_PHARMACYOS | PASS |
| TRANSACTION_READ_ONLY | PASS |
| STAGING_HAS_21_VIEWS | PASS |
| INTERMEDIATE_HAS_4_VIEWS | PASS |
| CORE_SCHEMA_EMPTY | PASS |
| MARTS_SCHEMA_EMPTY | PASS |
| PUBLIC_TABLES_21 | PASS |
| PUBLIC_VIEWS_0 | PASS |
| ALL_REVIEWED_RELATION_COUNTS_MATCH | FAIL |
| RXNORM_CROSSWALK_RXCUI_COVERAGE | PASS |
| RXNORM_ATOM_PARENT_COVERAGE | PASS |
| RXNORM_ATTRIBUTE_PARENT_COVERAGE | PASS |
| DAILYMED_PARENT_COVERAGE | PASS |
| PROVIDER_TAXONOMY_PARENT_COVERAGE | PASS |
| PROVIDER_TAXONOMY_COMPOSITE_GRAIN | PASS |
| DAILYMED_IDENTIFIER_ALIAS_PRESENT | PASS |

## Overall status: REVIEW_REQUIRED

## Safety

- Database modified: False
- Core models executed: False
- Migration executed: False
- Transaction mode: Read-only
