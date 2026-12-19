# Soda, dbt, and Great Expectations Overlap Review

## Evidence inventory

- Soda contracts: 7
- Soda check definitions: 50
- Soda check-level overlap records: 50
- dbt tests: 242
- Soda log files inspected: 14

## Soda validation log status

- REVIEW: 14

## Check-level overlap classification

- DISTINCT_SCHEMA_CONTRACT: 7
- NO_DIRECT_DBT_MATCH_FOUND: 14
- POTENTIAL_SAME_RULE_REVIEW: 22
- SODA_SOURCE_VOLUME_CONTRACT: 7

## Per-contract evidence

| Relation | Soda checks | dbt candidates | Potential same rule | Test log | Verify log |
|---|---:|---:|---:|---|---|
| `dailymed_label_products` | 10 | 7 | 4 | REVIEW | REVIEW |
| `dailymed_labels` | 6 | 5 | 2 | REVIEW | REVIEW |
| `drug_ingredients` | 8 | 6 | 3 | REVIEW | REVIEW |
| `nppes_provider_taxonomies` | 6 | 8 | 3 | REVIEW | REVIEW |
| `nppes_providers` | 7 | 7 | 4 | REVIEW | REVIEW |
| `product_packages` | 7 | 7 | 3 | REVIEW | REVIEW |
| `products` | 6 | 22 | 3 | REVIEW | REVIEW |

## Interpretation

- A potential same-rule match is not automatically a confirmed duplicate.
- A source-level Soda check and a dbt staging-model test may represent the same assertion on separate objects.
- Soda schema and row-count checks are distinct from column-level dbt not-null and unique tests unless the underlying assertions match.
- Existing GX source-quality checks must be reviewed separately against the Soda definitions.
- No ownership decision is approved by this report.
- No existing contract or test was modified.
- No database changes were performed.
