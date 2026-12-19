# PharmacyOS Mart Grain Contracts

## `mart_product_360`
- Grain: one row per `product_id`.
- Base: `core.dim_drug_product`.
- Package metrics: aggregate `core.dim_drug_package` by product before joining.
- DailyMed metrics: aggregate `core.bridge_product_label` by product before joining.
- RxNorm metrics: aggregate `core.bridge_package_rxnorm` by product before joining.
- Products without packages, labels, or RxNorm assertions remain in the mart with zero counts.

## `mart_ndc_reconciliation`
- Grain: one row per `crosswalk_id`.
- Base: `core.bridge_package_rxnorm`.
- Parent lookups: package by `package_id`, product by `product_id`, concept by `rxcui`.
- Preserve raw and normalized FDA/RxNorm NDC values, evidence source, match method, match status, and source release date.

## `mart_dailymed_label_coverage`
- Grain: one row per `label_product_id`.
- Base: `core.bridge_product_label`.
- Parent lookups: label by `set_id`, product by `product_id`.
- Exact NDC match and document/SPL identifier comparison remain separate fields.
- Missing source titles remain NULL; no title is synthesized.

## `mart_rxnorm_terminology`
- Grain: one row per `rxcui`.
- Base: `core.dim_rxnorm_concept`.
- Crosswalk metrics are aggregated to RXCUI before joining.
- Concepts with no observed attributes remain present and receive `NO_OBSERVED_ATTRIBUTES`.
- Preferred atom term candidates remain an array.

## `mart_provider_directory`
- Grain: one row per `provider_id`.
- Base: `core.dim_healthcare_provider`.
- Taxonomy associations are aggregated by provider.
- Preserve source primary, non-primary, and unspecified counts and taxonomy-code arrays.
- Never infer a primary taxonomy.


<!-- MARTS_GRAIN_VERIFICATION_2026-12-17 -->

## Deployed grain verification — 2026-12-17

| Model | Grain | Verified rows | Unique grain | Non-null grain |
|---|---|---:|---|---|
| `mart_product_360` | `product_id` | 136,485 | PASS | PASS |
| `mart_ndc_reconciliation` | `crosswalk_id` | 336,580 | PASS | PASS |
| `mart_dailymed_label_coverage` | `label_product_id` | 426 | PASS | PASS |
| `mart_rxnorm_terminology` | `rxcui` | 83,087 | PASS | PASS |
| `mart_provider_directory` | `npi` | 112,753 | PASS | PASS |

Combined Mart output row count: **669,331**. This is the sum of independent model output counts, not a deduplicated entity total.
