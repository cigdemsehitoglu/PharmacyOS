# Intermediate Layer Grain and Evidence Rules

## Grain contract

| Model | One row per | Required key | Verified rows | Null key rows | Duplicate key rows |
|---|---|---|---:|---:|---:|
| `int_product_package` | Product package | `package_id` | 257,248 | 0 | 0 |
| `int_dailymed_label_product` | DailyMed label-product relationship | `label_product_id` | 426 | 0 | 0 |
| `int_rxnorm_package_match` | FDA package/RxNorm crosswalk assertion | `crosswalk_id` | 336,580 | 0 | 0 |
| `int_rxclass_membership` | RxClass membership row | `membership_id` | 327 | 0 | 0 |

The grain and counts above were independently checked after deployment. They are evidence for this recorded run and must be revalidated after a source refresh or model change.

## Cross-source evidence rules

### DailyMed

- Relationship NDC comparison and `document_id` versus product `spl_id` comparison are separate dimensions.
- Do not convert an exact NDC match into a claim of SPL identifier corroboration.
- Preserve `NOT_COMPARABLE` and difference statuses rather than filling missing identifiers or creating synthetic matches.
- Keep the model output alias `document_id_product_spl_id_status`.

### RxNorm

- Preserve raw NDC, normalized NDC, source release date, evidence source, match method, and match status.
- Do not treat raw-string equality as proof of normalized equivalence.
- A crosswalk assertion is source evidence, not automatically independent clinical confirmation.

### RxClass

- Preserve `sample_scope`, retrieval time, relationship source, source version, and version status.
- The current 327 membership rows are a stratified sample, not full population coverage.
- Do not generalize sample-based counts to the full RxCUI assessment population.

### Product packages

- Preserve the package-to-parent-product relationship.
- Do not multiply package rows when adding product attributes.
- Retain explicit parent-product match status.

## Deferred grains

- Product-ingredient canonical bridge: not approved until canonical ingredient identity mapping is reviewed.
- Provider-taxonomy: preserve all provider-taxonomy associations and identify providers without a primary taxonomy; do not infer a primary association.
- Sales and inventory movement: do not infer operational business semantics from empty source tables.
