# PharmacyOS Core Layer Implementation Plan

**Status:** Eight Core views deployed and validated; two ingredient identity models remain blocked
**Baseline:** 2026-12-17 Core readiness evidence
**Database:** `pharmacyos`, PostgreSQL 17.11

## 1. Scope and architecture

The Core layer provides reusable dimensions and relationship bridges above staging and intermediate models. Core models default to `view` materialization. No source-table changes are included.

## 2. Prepared models

| Model | Grain | Primary source | Materialization | Status |
|---|---|---|---|---|
| `dim_drug_product` | One row per `product_id` | `stg_public__products` | View | Deployed and validated |
| `dim_drug_package` | One row per `package_id` | `int_product_package` | View | Deployed and validated |
| `dim_spl_label` | One row per `set_id` | `stg_public__dailymed_labels` | View | Deployed and validated |
| `dim_rxnorm_concept` | One row per `rxcui` | RxNorm concepts, atoms, attributes | View | Deployed and validated |
| `dim_healthcare_provider` | One row per `provider_id` | `stg_public__nppes_providers` | View | Deployed and validated |
| `bridge_product_label` | One row per `label_product_id` | `int_dailymed_label_product` | View | Deployed and validated |
| `bridge_package_rxnorm` | One row per `crosswalk_id` | `int_rxnorm_package_match` | View | Deployed and validated; RXCUI coverage passed |
| `bridge_provider_taxonomy` | One row per `taxonomy_id` / unique `(npi, taxonomy_code)` | NPPES provider-taxonomy associations | View | Deployed and validated |

## 3. Blocked models

| Model | Reason | Release condition |
|---|---|---|
| `dim_ingredient_concept` | Canonical ingredient identity mappings are not approved | Approve a source-aware ingredient identity crosswalk |
| `bridge_product_ingredient` | Depends on canonical ingredient identity | Approve ingredient mappings, strength semantics, and combination-product handling |

## 4. Key design decisions

- Product and package remain separate entities.
- Manufacturer remains source text; no manufacturer organization identity is inferred.
- DailyMed `set_id` is the label key. `document_id` is not treated as unique.
- DailyMed exact NDC comparison remains separate from `document_id` versus product `spl_id` comparison.
- RxNorm concept grain remains one row per RXCUI. Atom and attribute details are aggregated before joining to the concept dimension to avoid multiplying concept rows.
- Multiple preferred RxNorm atom-term candidates are retained as an array; no arbitrary preferred term selection is made.
- Raw and normalized NDC values, assertion source, match method, status, and release information remain visible in the package-RxNorm bridge.
- Provider taxonomy association flags are retained as supplied. Missing primary associations are not inferred.
- Sales, stock lots, inventory movements, and suppliers remain outside this reference-data Core deployment because their operational source tables were confirmed empty.

## 5. Deployment gates

1. Confirm the 21 staging and four intermediate views remain present.
2. Confirm `core` is empty before the first deployment.
3. Check all RxNorm crosswalk RXCUIs against `dim_rxnorm_concept` source coverage.
4. Confirm NPPES provider-taxonomy associations have provider matches.
5. Confirm DailyMed label and product parents exist.
6. Confirm expected grains and row counts.
7. Deploy only the eight prepared views.
8. Run Core dbt tests and inspect all results.
9. Export postflight evidence and update the model registry only after deployment passes.

## 6. Safety

No migration, database DDL, or dbt Core execution is performed by the file generator. The Core model files are preparation assets only.

## 7. Recorded deployment result

The dated Core deployment report records eight successful view builds, 36 passing tests, all eight expected grains, complete package-RxNorm RXCUI parent coverage, the required DailyMed evidence field, the RxNorm preferred-term array type, and an unchanged public source-table baseline. See `CORE_LAYER_DEPLOYMENT_COMPLETION_REPORT.md`.
