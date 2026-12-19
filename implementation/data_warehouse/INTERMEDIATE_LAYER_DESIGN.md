# PharmacyOS Intermediate Layer Design

## Architecture

Source PostgreSQL -> Staging -> Intermediate -> Core -> Marts

All intermediate models are initially planned as dbt views.
No intermediate SQL models or database objects are created by this document.

## Design principles

- Preserve source identifiers and provenance.
- Do not invent canonical ingredient identities.
- Do not treat source assertions as clinical confirmation.
- Preserve RxClass sample scope and source version.
- Keep operational transaction data separate from pharmaceutical intelligence.
- Add materialization only after performance measurements.

## Candidate models

### int_product_package

- Grain: One source package associated with one product
- Purpose: Standardize FDA product-package attributes and preserve source identifiers.
- Dependencies: stg_public__products;stg_public__product_packages
- Status: READY_FOR_DESIGN
- Open issue: Confirm package NDC normalization policy before adding normalized identifiers.

### int_product_ingredient

- Grain: One product-ingredient-strength source association
- Purpose: Standardize ingredient names and strengths while retaining source-level identity.
- Dependencies: stg_public__products;stg_public__drug_ingredients
- Status: BLOCKED
- Open issue: Canonical ingredient identity and source mapping require review.

### int_dailymed_label_product

- Grain: One DailyMed label-product association
- Purpose: Combine label metadata and product links while retaining NDC evidence.
- Dependencies: stg_public__dailymed_labels;stg_public__dailymed_label_products;stg_public__products
- Status: READY_FOR_DESIGN
- Open issue: Keep NDC match evidence separate from document ID or SPL corroboration.

### int_rxnorm_package_match

- Grain: One FDA package to RxNorm NDC assertion match
- Purpose: Prepare the existing package-level RxNorm reconciliation with source evidence.
- Dependencies: stg_public__rxnorm_fda_package_crosswalk;stg_public__rxnorm_ndc_crosswalk;stg_public__product_packages;stg_public__products
- Status: READY_FOR_DESIGN
- Open issue: Preserve match method, evidence source, status and release date.

### int_provider_taxonomy

- Grain: One provider-taxonomy association
- Purpose: Combine NPI provider attributes with individual taxonomy associations.
- Dependencies: stg_public__nppes_providers;stg_public__nppes_provider_taxonomies
- Status: READY_FOR_DESIGN
- Open issue: Validate primary taxonomy consistency without silently choosing a replacement.

### int_rxclass_membership

- Grain: One captured RxClass membership assertion
- Purpose: Standardize classification membership and source-version metadata.
- Dependencies: stg_public__rxclass_memberships;stg_public__rxclass_classes;stg_public__rxclass_source_versions
- Status: READY_FOR_DESIGN
- Open issue: Retain sample scope and version status; do not imply complete RxCUI coverage.

### int_sales_line

- Grain: One recorded sales line
- Purpose: Prepare sales, sale item, product and optional lot relationships.
- Dependencies: stg_public__sales;stg_public__sale_items;stg_public__products;stg_public__stock_lots
- Status: REVIEW_REQUIRED
- Open issue: Validate sale status, quantity, price and lot attribution rules.

### int_inventory_movement

- Grain: One recorded inventory movement
- Purpose: Prepare inventory movement records with product, lot and optional sale context.
- Dependencies: stg_public__inventory_movements;stg_public__products;stg_public__stock_lots;stg_public__sales
- Status: REVIEW_REQUIRED
- Open issue: Validate movement types, quantity sign conventions and relationship semantics.

## Implementation gate

Before creating SQL models, verify source column semantics, join cardinality,
null behavior, duplicate behavior and reconciliation rules.

No database DDL, migration, dbt run or dbt build is authorized by this design artifact.
