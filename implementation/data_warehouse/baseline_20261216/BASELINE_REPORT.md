# PharmacyOS PostgreSQL Baseline

Generated: 2026-12-16T22:00:27.076950+03:00
Database: pharmacyos
PostgreSQL: 17.11
Transaction read-only: on

## Inventory Summary

- Tables: 21
- Columns: 223
- Constraints: 232
- Indexes: 58
- Views: 0

## Table Inventory

| Table | Estimated rows | Total size (MB) |
|---|---:|---:|
| dailymed_label_products | 426 | 0.21 |
| dailymed_labels | 303 | 0.29 |
| drug_ingredients | 218302 | 36.67 |
| inventory_movements | -1 | 0.03 |
| nppes_provider_taxonomies | 187237 | 39.13 |
| nppes_providers | 112753 | 37.88 |
| product_packages | 257248 | 90.03 |
| products | 136485 | 82.24 |
| rxclass_classes | 22667 | 2.82 |
| rxclass_memberships | 327 | 0.16 |
| rxclass_source_versions | -1 | 0.03 |
| rxnorm_atoms | 248232 | 68.43 |
| rxnorm_attributes | 3391528 | 1176.84 |
| rxnorm_concepts | 83087 | 10.48 |
| rxnorm_fda_package_crosswalk | 336580 | 101.57 |
| rxnorm_ndc_crosswalk | 444348 | 156.24 |
| rxnorm_relationships | 2600961 | 921.02 |
| sale_items | -1 | 0.02 |
| sales | -1 | 0.02 |
| stock_lots | -1 | 0.03 |
| suppliers | -1 | 0.02 |

## Constraint Types

- CHECK: 120
- FOREIGN KEY: 20
- PRIMARY KEY: 24
- UNIQUE: 68

## Integrity and Scope

- Source tables were not modified.
- No ETL was executed.
- No migrations were executed.
- No database objects were created or altered.
- Row counts are PostgreSQL catalog estimates.
- Metadata scope is the public schema.
