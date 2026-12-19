# Core dbt Models — Implementation Guide

All prepared Core models are materialized as views in schema `core`.

## Model dependency order

dbt will resolve dependencies through `ref()`:

- `dim_drug_product` <- `stg_public__products`
- `dim_drug_package` <- `int_product_package`
- `dim_spl_label` <- `stg_public__dailymed_labels`
- `dim_rxnorm_concept` <- concepts + atom/attribute RXCUI aggregates
- `dim_healthcare_provider` <- `stg_public__nppes_providers`
- `bridge_product_label` <- intermediate DailyMed + product/label dimensions
- `bridge_package_rxnorm` <- intermediate package crosswalk + package/product/RxNorm dimensions
- `bridge_provider_taxonomy` <- provider-taxonomy staging + provider dimension

## Tests

`schema.yml` defines model-level not-null, unique, and relationship tests. A singular SQL test validates unique `(npi, taxonomy_code)` in `bridge_provider_taxonomy`.

## Deployment gate

Run the Core parent-coverage and grain preflight before executing `dbt run`. The package-RxNorm RXCUI relationship is specifically marked for coverage review.

## Deployment status

All eight approved Core view models are deployed in schema `core` and their 36 dbt tests passed in the recorded 2026-12-17 deployment. The two canonical ingredient identity models are not included in the deployed set. See the Data Warehouse Core deployment completion report for row counts and postflight checks.
