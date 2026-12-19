# Core Layer Evidence and Limitations

**Evidence source:** `CORE_READINESS_EVIDENCE_BUNDLE.zip`, generated 2026-12-17.
**Database:** `pharmacyos`, PostgreSQL 17.11.
**Evidence transaction:** Read-only.

## Confirmed source counts

| Relation | Rows |
|---|---:|
| `stg_public__products` | 136,485 |
| `stg_public__product_packages` | 257,248 |
| `stg_public__dailymed_labels` | 303 |
| `stg_public__rxnorm_concepts` | 83,087 |
| `stg_public__nppes_providers` | 112,753 |
| `stg_public__nppes_provider_taxonomies` | 187,237 |
| `stg_public__rxnorm_atoms` | 248,232 |
| `stg_public__rxnorm_attributes` | 3,391,518 |
| `int_product_package` | 257,248 |
| `int_dailymed_label_product` | 426 |
| `int_rxnorm_package_match` | 336,580 |

## Confirmed key evidence

- `product_id`: 136,485 rows, 136,485 distinct, zero null.
- `package_id`: 257,248 rows, 257,248 distinct, zero null.
- DailyMed `set_id`: 303 rows, 303 distinct, zero null.
- RxNorm `rxcui`: 83,087 rows, 83,087 distinct, zero null.
- NPPES `provider_id`: 112,753 rows, 112,753 distinct, zero null.
- NPPES `npi`: 112,753 rows, 112,753 distinct, zero null.
- Provider-taxonomy `taxonomy_id`: 187,237 rows, 187,237 distinct, zero null.
- Provider-taxonomy `(npi, taxonomy_code)`: 187,237 distinct pairs, zero null composite keys.
- Intermediate model keys for package, DailyMed relationship, and RxNorm crosswalk are unique and non-null in the supplied evidence.

## Known limitations retained

1. 2,303 providers have taxonomy associations but no primary association flag. Do not infer a primary taxonomy.
2. DailyMed exact NDC matching is distinct from document ID / product SPL ID comparison.
3. DailyMed source records may lack titles; title completeness is not a Core not-null requirement.
4. RxNorm attributes are many-per-concept and cover 57,753 distinct RXCUIs in the reviewed baseline. Aggregate them before joining to concept grain.
5. RxClass membership is a stratified sample, not complete RXCUI population coverage.
6. Ingredient canonicalization remains blocked; no canonical ingredient model is prepared for execution.
7. Operational source tables are empty and excluded from this Core reference-data deployment.
8. The supplied evidence does not establish the full RXCUI coverage of every package-RxNorm crosswalk row. That relationship must be checked in the deployment preflight.

## Deployment status

The eight approved Core views were deployed and validated on 2026-12-17. The deployment report records eight successful view builds, 36 passing dbt tests, expected row counts and grains, zero missing package-RxNorm concept parents, and an unchanged public source baseline. See `CORE_LAYER_DEPLOYMENT_COMPLETION_REPORT.md` and the dated audit evidence.
