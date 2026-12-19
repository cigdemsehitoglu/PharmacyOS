# PharmacyOS Source Schema Profile

- Generated: 2026-12-17T15:28:09
- Database: pharmacyos
- Transaction read-only: on
- Default transaction read-only: on
- Public base tables: 21
- Total columns: 223

## Table inventory

| Table | Columns |
|---|---:|
| `dailymed_label_products` | 4 |
| `dailymed_labels` | 8 |
| `drug_ingredients` | 4 |
| `inventory_movements` | 9 |
| `nppes_provider_taxonomies` | 5 |
| `nppes_providers` | 22 |
| `product_packages` | 6 |
| `products` | 19 |
| `rxclass_classes` | 6 |
| `rxclass_memberships` | 15 |
| `rxclass_source_versions` | 4 |
| `rxnorm_atoms` | 20 |
| `rxnorm_attributes` | 17 |
| `rxnorm_concepts` | 5 |
| `rxnorm_fda_package_crosswalk` | 14 |
| `rxnorm_ndc_crosswalk` | 13 |
| `rxnorm_relationships` | 20 |
| `sale_items` | 7 |
| `sales` | 7 |
| `stock_lots` | 10 |
| `suppliers` | 8 |

## Column details

### `dailymed_label_products`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `label_product_id` | `bigint` (`int8`) | NO |  |
| `set_id` | `character varying` (`varchar`) | NO |  |
| `product_id` | `bigint` (`int8`) | NO |  |
| `ndc` | `character varying` (`varchar`) | YES |  |

### `dailymed_labels`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `set_id` | `character varying` (`varchar`) | NO |  |
| `document_id` | `character varying` (`varchar`) | YES |  |
| `title` | `text` (`text`) | YES |  |
| `published_date` | `date` (`date`) | YES |  |
| `manufacturer` | `text` (`text`) | YES |  |
| `category` | `character varying` (`varchar`) | YES |  |
| `source_filename` | `text` (`text`) | YES |  |
| `loaded_at` | `timestamp with time zone` (`timestamptz`) | NO | CURRENT_TIMESTAMP |

### `drug_ingredients`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `ingredient_id` | `bigint` (`int8`) | NO |  |
| `product_id` | `bigint` (`int8`) | NO |  |
| `ingredient_name` | `text` (`text`) | NO |  |
| `strength` | `text` (`text`) | YES |  |

### `inventory_movements`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `movement_id` | `bigint` (`int8`) | NO |  |
| `product_id` | `bigint` (`int8`) | NO |  |
| `lot_id` | `bigint` (`int8`) | YES |  |
| `sale_id` | `bigint` (`int8`) | YES |  |
| `movement_type` | `character varying` (`varchar`) | NO |  |
| `quantity_change` | `integer` (`int4`) | NO |  |
| `movement_date` | `timestamp with time zone` (`timestamptz`) | NO | CURRENT_TIMESTAMP |
| `notes` | `text` (`text`) | YES |  |
| `created_at` | `timestamp with time zone` (`timestamptz`) | NO | CURRENT_TIMESTAMP |

### `nppes_provider_taxonomies`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `taxonomy_id` | `bigint` (`int8`) | NO |  |
| `npi` | `character varying` (`varchar`) | NO |  |
| `taxonomy_code` | `character varying` (`varchar`) | NO |  |
| `is_primary_taxonomy` | `boolean` (`bool`) | NO | false |
| `created_at` | `timestamp with time zone` (`timestamptz`) | NO | CURRENT_TIMESTAMP |

### `nppes_providers`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `provider_id` | `bigint` (`int8`) | NO |  |
| `npi` | `character varying` (`varchar`) | NO |  |
| `entity_type` | `text` (`text`) | YES |  |
| `organization_name` | `text` (`text`) | YES |  |
| `last_name` | `text` (`text`) | YES |  |
| `first_name` | `text` (`text`) | YES |  |
| `middle_name` | `text` (`text`) | YES |  |
| `credential` | `text` (`text`) | YES |  |
| `address_line_1` | `text` (`text`) | YES |  |
| `address_line_2` | `text` (`text`) | YES |  |
| `city` | `text` (`text`) | YES |  |
| `state` | `text` (`text`) | YES |  |
| `postal_code` | `character varying` (`varchar`) | YES |  |
| `country_code` | `text` (`text`) | YES |  |
| `telephone` | `character varying` (`varchar`) | YES |  |
| `taxonomy_code` | `character varying` (`varchar`) | YES |  |
| `is_primary_taxonomy` | `boolean` (`bool`) | YES |  |
| `deactivation_date` | `date` (`date`) | YES |  |
| `reactivation_date` | `date` (`date`) | YES |  |
| `last_update_date` | `date` (`date`) | YES |  |
| `created_at` | `timestamp with time zone` (`timestamptz`) | NO | CURRENT_TIMESTAMP |
| `updated_at` | `timestamp with time zone` (`timestamptz`) | NO | CURRENT_TIMESTAMP |

### `product_packages`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `package_id` | `bigint` (`int8`) | NO |  |
| `product_id` | `bigint` (`int8`) | NO |  |
| `package_ndc` | `character varying` (`varchar`) | YES |  |
| `description` | `text` (`text`) | YES |  |
| `marketing_start_date` | `date` (`date`) | YES |  |
| `sample` | `boolean` (`bool`) | YES |  |

### `products`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `product_id` | `bigint` (`int8`) | NO |  |
| `ndc` | `character varying` (`varchar`) | YES |  |
| `product_name` | `text` (`text`) | NO |  |
| `brand_name` | `text` (`text`) | YES |  |
| `generic_name` | `text` (`text`) | YES |  |
| `dosage_form` | `text` (`text`) | YES |  |
| `strength` | `text` (`text`) | YES |  |
| `manufacturer` | `text` (`text`) | YES |  |
| `product_type` | `text` (`text`) | YES |  |
| `route` | `text` (`text`) | YES |  |
| `marketing_category` | `text` (`text`) | YES |  |
| `application_number` | `text` (`text`) | YES |  |
| `spl_id` | `character varying` (`varchar`) | YES |  |
| `marketing_start_date` | `date` (`date`) | YES |  |
| `marketing_end_date` | `date` (`date`) | YES |  |
| `listing_expiration_date` | `date` (`date`) | YES |  |
| `finished` | `boolean` (`bool`) | YES |  |
| `is_active` | `boolean` (`bool`) | NO | true |
| `created_at` | `timestamp with time zone` (`timestamptz`) | NO | CURRENT_TIMESTAMP |

### `rxclass_classes`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `class_type` | `text` (`text`) | NO |  |
| `class_id` | `text` (`text`) | NO |  |
| `class_name` | `text` (`text`) | YES |  |
| `class_url` | `text` (`text`) | YES |  |
| `source_endpoint` | `text` (`text`) | NO |  |
| `retrieved_at` | `timestamp with time zone` (`timestamptz`) | NO |  |

### `rxclass_memberships`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `membership_id` | `bigint` (`int8`) | NO |  |
| `query_rxcui` | `text` (`text`) | NO |  |
| `member_rxcui` | `text` (`text`) | NO |  |
| `member_name` | `text` (`text`) | YES |  |
| `member_tty` | `text` (`text`) | YES |  |
| `class_type` | `text` (`text`) | NO |  |
| `class_id` | `text` (`text`) | NO |  |
| `class_name` | `text` (`text`) | YES |  |
| `class_url` | `text` (`text`) | YES |  |
| `rela` | `text` (`text`) | NO |  |
| `rela_source` | `text` (`text`) | NO |  |
| `source_version` | `text` (`text`) | YES |  |
| `version_status` | `text` (`text`) | NO |  |
| `sample_scope` | `text` (`text`) | NO |  |
| `retrieved_at` | `timestamp with time zone` (`timestamptz`) | NO |  |

### `rxclass_source_versions`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `rela_source` | `text` (`text`) | NO |  |
| `source_version` | `text` (`text`) | YES |  |
| `version_status` | `text` (`text`) | NO |  |
| `retrieved_at` | `timestamp with time zone` (`timestamptz`) | NO |  |

### `rxnorm_atoms`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `rxaui` | `character varying` (`varchar`) | NO |  |
| `rxcui` | `character varying` (`varchar`) | NO |  |
| `lat` | `text` (`text`) | YES |  |
| `ts` | `text` (`text`) | YES |  |
| `lui` | `text` (`text`) | YES |  |
| `stt` | `text` (`text`) | YES |  |
| `sui` | `text` (`text`) | YES |  |
| `ispref` | `text` (`text`) | YES |  |
| `saui` | `text` (`text`) | YES |  |
| `scui` | `text` (`text`) | YES |  |
| `sdui` | `text` (`text`) | YES |  |
| `sab` | `text` (`text`) | YES |  |
| `tty` | `text` (`text`) | YES |  |
| `code` | `text` (`text`) | YES |  |
| `str` | `text` (`text`) | YES |  |
| `srl` | `text` (`text`) | YES |  |
| `suppress` | `text` (`text`) | YES |  |
| `cvf` | `text` (`text`) | YES |  |
| `source_release_date` | `date` (`date`) | NO |  |
| `loaded_at` | `timestamp with time zone` (`timestamptz`) | NO | now() |

### `rxnorm_attributes`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `attribute_id` | `bigint` (`int8`) | NO |  |
| `source_row_hash` | `text` (`text`) | NO |  |
| `rxcui` | `character varying` (`varchar`) | YES |  |
| `lui` | `text` (`text`) | YES |  |
| `sui` | `text` (`text`) | YES |  |
| `rxaui` | `text` (`text`) | YES |  |
| `stype` | `text` (`text`) | YES |  |
| `code` | `text` (`text`) | YES |  |
| `atui` | `text` (`text`) | YES |  |
| `satui` | `text` (`text`) | YES |  |
| `atn` | `text` (`text`) | YES |  |
| `sab` | `text` (`text`) | YES |  |
| `atv` | `text` (`text`) | YES |  |
| `suppress` | `text` (`text`) | YES |  |
| `cvf` | `text` (`text`) | YES |  |
| `source_release_date` | `date` (`date`) | NO |  |
| `loaded_at` | `timestamp with time zone` (`timestamptz`) | NO | now() |

### `rxnorm_concepts`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `rxcui` | `character varying` (`varchar`) | NO |  |
| `source_release_date` | `date` (`date`) | NO |  |
| `release_label` | `text` (`text`) | NO |  |
| `atom_count` | `integer` (`int4`) | NO | 0 |
| `loaded_at` | `timestamp with time zone` (`timestamptz`) | NO | now() |

### `rxnorm_fda_package_crosswalk`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `crosswalk_id` | `bigint` (`int8`) | NO |  |
| `package_id` | `bigint` (`int8`) | NO |  |
| `product_id` | `bigint` (`int8`) | NO |  |
| `ndc_assertion_id` | `bigint` (`int8`) | NO |  |
| `fda_package_ndc_raw` | `text` (`text`) | NO |  |
| `fda_ndc_normalized` | `character varying` (`varchar`) | NO |  |
| `rxnorm_ndc_raw` | `text` (`text`) | NO |  |
| `rxnorm_ndc_normalized` | `character varying` (`varchar`) | NO |  |
| `rxnorm_rxcui` | `character varying` (`varchar`) | NO |  |
| `evidence_source` | `text` (`text`) | NO |  |
| `match_method` | `text` (`text`) | NO |  |
| `match_status` | `text` (`text`) | NO |  |
| `source_release_date` | `date` (`date`) | NO |  |
| `loaded_at` | `timestamp with time zone` (`timestamptz`) | NO | now() |

### `rxnorm_ndc_crosswalk`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `ndc_assertion_id` | `bigint` (`int8`) | NO |  |
| `attribute_hash` | `text` (`text`) | NO |  |
| `rxcui` | `character varying` (`varchar`) | NO |  |
| `rxaui` | `text` (`text`) | YES |  |
| `stype` | `text` (`text`) | YES |  |
| `code` | `text` (`text`) | YES |  |
| `atui` | `text` (`text`) | YES |  |
| `source_sab` | `text` (`text`) | NO |  |
| `ndc_raw` | `text` (`text`) | NO |  |
| `ndc_normalized` | `character varying` (`varchar`) | YES |  |
| `suppress` | `text` (`text`) | YES |  |
| `source_release_date` | `date` (`date`) | NO |  |
| `loaded_at` | `timestamp with time zone` (`timestamptz`) | NO | now() |

### `rxnorm_relationships`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `relationship_id` | `bigint` (`int8`) | NO |  |
| `source_row_hash` | `text` (`text`) | NO |  |
| `rxcui1` | `character varying` (`varchar`) | YES |  |
| `rxaui1` | `text` (`text`) | YES |  |
| `stype1` | `text` (`text`) | YES |  |
| `rel` | `text` (`text`) | YES |  |
| `rxcui2` | `character varying` (`varchar`) | YES |  |
| `rxaui2` | `text` (`text`) | YES |  |
| `stype2` | `text` (`text`) | YES |  |
| `rela` | `text` (`text`) | YES |  |
| `rui` | `text` (`text`) | YES |  |
| `srui` | `text` (`text`) | YES |  |
| `sab` | `text` (`text`) | YES |  |
| `sl` | `text` (`text`) | YES |  |
| `dir` | `text` (`text`) | YES |  |
| `rg` | `text` (`text`) | YES |  |
| `suppress` | `text` (`text`) | YES |  |
| `cvf` | `text` (`text`) | YES |  |
| `source_release_date` | `date` (`date`) | NO |  |
| `loaded_at` | `timestamp with time zone` (`timestamptz`) | NO | now() |

### `sale_items`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `sale_item_id` | `bigint` (`int8`) | NO |  |
| `sale_id` | `bigint` (`int8`) | NO |  |
| `product_id` | `bigint` (`int8`) | NO |  |
| `lot_id` | `bigint` (`int8`) | YES |  |
| `quantity` | `integer` (`int4`) | NO |  |
| `unit_price` | `numeric` (`numeric`) | NO |  |
| `line_total` | `numeric` (`numeric`) | YES |  |

### `sales`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `sale_id` | `bigint` (`int8`) | NO |  |
| `sale_number` | `character varying` (`varchar`) | NO |  |
| `sold_at` | `timestamp with time zone` (`timestamptz`) | NO | CURRENT_TIMESTAMP |
| `sale_status` | `character varying` (`varchar`) | NO | 'COMPLETED'::character varying |
| `payment_method` | `character varying` (`varchar`) | YES |  |
| `total_amount` | `numeric` (`numeric`) | NO | 0 |
| `created_at` | `timestamp with time zone` (`timestamptz`) | NO | CURRENT_TIMESTAMP |

### `stock_lots`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `lot_id` | `bigint` (`int8`) | NO |  |
| `product_id` | `bigint` (`int8`) | NO |  |
| `supplier_id` | `bigint` (`int8`) | YES |  |
| `lot_number` | `character varying` (`varchar`) | NO |  |
| `quantity_received` | `integer` (`int4`) | NO |  |
| `quantity_on_hand` | `integer` (`int4`) | NO |  |
| `unit_cost` | `numeric` (`numeric`) | NO |  |
| `received_date` | `date` (`date`) | NO | CURRENT_DATE |
| `expiration_date` | `date` (`date`) | YES |  |
| `created_at` | `timestamp with time zone` (`timestamptz`) | NO | CURRENT_TIMESTAMP |

### `suppliers`

| Column | Type | Nullable | Default |
|---|---|---|---|
| `supplier_id` | `bigint` (`int8`) | NO |  |
| `supplier_name` | `character varying` (`varchar`) | NO |  |
| `contact_name` | `character varying` (`varchar`) | YES |  |
| `email` | `character varying` (`varchar`) | YES |  |
| `phone` | `character varying` (`varchar`) | YES |  |
| `address` | `text` (`text`) | YES |  |
| `is_active` | `boolean` (`bool`) | NO | true |
| `created_at` | `timestamp with time zone` (`timestamptz`) | NO | CURRENT_TIMESTAMP |
