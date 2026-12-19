# PharmacyOS Core Model Readiness Evidence

- Database: pharmacyos
- PostgreSQL: 17.11
- Transaction read-only: on
- Audit timestamp: 2026-12-17T18:30:56.426552+03:00

## Relation inventory

| Schema | Relation | Rows | Expected | Status |
|---|---|---:|---:|---|
| staging | stg_public__products | 136485 | 136485 | PASS |
| staging | stg_public__product_packages | 257248 | 257248 | PASS |
| staging | stg_public__dailymed_labels | 303 | 303 | PASS |
| staging | stg_public__rxnorm_concepts | 83087 | 83087 | PASS |
| staging | stg_public__nppes_providers | 112753 | 112753 | PASS |
| staging | stg_public__nppes_provider_taxonomies | 187237 | 187237 | PASS |
| intermediate | int_product_package | 257248 | 257248 | PASS |
| intermediate | int_dailymed_label_product | 426 | 426 | PASS |
| intermediate | int_rxnorm_package_match | 336580 | 336580 | PASS |
| staging | stg_public__rxnorm_atoms | 248232 | N/A | PASS |
| staging | stg_public__rxnorm_attributes | 3391518 | N/A | PASS |

## Column inventory

### staging.stg_public__products

product_id, ndc, product_name, brand_name, generic_name, dosage_form, strength, manufacturer, product_type, route, marketing_category, application_number, spl_id, marketing_start_date, marketing_end_date, listing_expiration_date, finished, is_active, created_at

### staging.stg_public__product_packages

package_id, product_id, package_ndc, description, marketing_start_date, sample

### staging.stg_public__dailymed_labels

set_id, document_id, title, published_date, manufacturer, category, source_filename, loaded_at

### staging.stg_public__rxnorm_concepts

rxcui, source_release_date, release_label, atom_count, loaded_at

### staging.stg_public__nppes_providers

provider_id, npi, entity_type, organization_name, last_name, first_name, middle_name, credential, address_line_1, address_line_2, city, state, postal_code, country_code, telephone, taxonomy_code, is_primary_taxonomy, deactivation_date, reactivation_date, last_update_date, created_at, updated_at

### staging.stg_public__nppes_provider_taxonomies

taxonomy_id, npi, taxonomy_code, is_primary_taxonomy, created_at

### intermediate.int_product_package

package_id, product_id, package_ndc, package_description, package_marketing_start_date, sample, product_ndc, product_name, brand_name, generic_name, dosage_form, strength, manufacturer, product_type, route, marketing_category, application_number, spl_id, product_match_status

### intermediate.int_dailymed_label_product

label_product_id, set_id, product_id, relationship_ndc, document_id, label_title, published_date, label_manufacturer, label_category, source_filename, label_loaded_at, product_ndc, product_name, brand_name, generic_name, product_manufacturer, product_spl_id, label_match_status, product_match_status, ndc_match_status, document_id_product_spl_id_status

### intermediate.int_rxnorm_package_match

crosswalk_id, package_id, product_id, ndc_assertion_id, fda_package_ndc_raw, fda_ndc_normalized, rxnorm_ndc_raw, rxnorm_ndc_normalized, rxnorm_rxcui, evidence_source, match_method, match_status, source_release_date, loaded_at, source_package_ndc, source_product_ndc, package_match_status, product_match_status, package_ndc_evidence_status

### staging.stg_public__rxnorm_atoms

rxaui, rxcui, lat, ts, lui, stt, sui, ispref, saui, scui, sdui, sab, tty, code, str, srl, suppress, cvf, source_release_date, loaded_at

### staging.stg_public__rxnorm_attributes

attribute_id, source_row_hash, rxcui, lui, sui, rxaui, stype, code, atui, satui, atn, sab, atv, suppress, cvf, source_release_date, loaded_at

## Key uniqueness

| Relation | Key | Rows | Distinct | Nulls |
|---|---|---:|---:|---:|
| stg_public__products | product_id | 136485 | 136485 | 0 |
| stg_public__product_packages | package_id | 257248 | 257248 | 0 |
| stg_public__dailymed_labels | set_id | 303 | 303 | 0 |
| stg_public__rxnorm_concepts | rxcui | 83087 | 83087 | 0 |
| stg_public__nppes_providers | provider_id | 112753 | 112753 | 0 |
| stg_public__nppes_providers | npi | 112753 | 112753 | 0 |
| stg_public__nppes_provider_taxonomies | taxonomy_id | 187237 | 187237 | 0 |
| int_product_package | package_id | 257248 | 257248 | 0 |
| int_dailymed_label_product | label_product_id | 426 | 426 | 0 |
| int_rxnorm_package_match | crosswalk_id | 336580 | 336580 | 0 |

## Provider-taxonomy composite grain

- Rows: 187237
- Distinct `(npi, taxonomy_code)`: 187237
- Null composite keys: 0

## DailyMed evidence field

- `document_id_product_spl_id_status` present: True

- stg_public__rxnorm_atoms: {'rows': 248232, 'distinct_rxcui': 83087, 'null_rxcui': 0}
- stg_public__rxnorm_attributes: {'rows': 3391518, 'distinct_rxcui': 57753, 'null_rxcui': 0}

## Schema inventory

- core: 8 relations
- intermediate: 4 relations
- marts: 5 relations
- staging: 21 relations

## Safety

- Database modified: False
- Core models created: False
- Migration executed: False
- Audit transaction: Read-only
