# PharmacyOS Core Layer

## Purpose

The Core layer publishes reusable conformed dimensions and relationship bridges. It sits between the Intermediate layer and analytical marts:

`public source -> staging -> intermediate -> core -> marts`

Core models are initially materialized as views. They preserve source keys, evidence, and source semantics. They do not rewrite the source schema.

## Initial implementation scope

Eight models are prepared:

- `dim_drug_product`
- `dim_drug_package`
- `dim_spl_label`
- `dim_rxnorm_concept`
- `dim_healthcare_provider`
- `bridge_product_label`
- `bridge_package_rxnorm`
- `bridge_provider_taxonomy`

Two models remain blocked:

- `dim_ingredient_concept`
- `bridge_product_ingredient`

They require reviewed canonical ingredient identity mappings. Raw ingredient names must not be silently promoted to canonical concepts.

## Validation

Run the Core read-only deployment preflight before model execution. It must verify parent-key coverage, join cardinality, model grains, and the unchanged `public` baseline.

Core SQL is created only after the required source-to-target fields are confirmed. After deployment, run Core dbt tests and compare each model's row count and grain to its reviewed evidence.

## Deployment status

The eight approved Core views have been deployed and validated in PostgreSQL `pharmacyos` on 2026-12-17. All 36 Core dbt tests passed. See `CORE_LAYER_DEPLOYMENT_COMPLETION_REPORT.md` and the dated audit report for row-grain and postflight evidence. The two ingredient identity models remain blocked pending approved canonical mappings.
