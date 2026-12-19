# PharmacyOS — RXNORM TERMINOLOGY ERD

## Included Tables

- `rxnorm_concepts`
- `rxnorm_atoms`
- `rxnorm_attributes`
- `rxnorm_relationships`
- `rxnorm_ndc_crosswalk`
- `rxnorm_fda_package_crosswalk`

## Diagram Files

- PNG: `../../diagrams/domains/pharmacyos_erd_rxnorm.png`
- SVG: `../../diagrams/domains/pharmacyos_erd_rxnorm.svg`

## Relationship Coverage

- Tables: 6
- Columns: 89
- Internal foreign keys: 5
- External foreign key references: 2

## External Relationships

- `rxnorm_fda_package_crosswalk.package_id` references `product_packages.package_id`
- `rxnorm_fda_package_crosswalk.product_id` references `products.product_id`

## Interpretation

The diagram displays actual PostgreSQL columns and declared foreign key relationships within this domain.
External foreign key references are documented separately and are not drawn as internal domain relationships.
Composite primary keys are marked on every participating column.
