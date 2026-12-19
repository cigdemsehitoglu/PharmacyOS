# PharmacyOS — PHARMACY OPERATIONS ERD

## Included Tables

- `suppliers`
- `stock_lots`
- `sales`
- `sale_items`
- `inventory_movements`

## Diagram Files

- PNG: `../../diagrams/domains/pharmacyos_erd_pharmacy_operations.png`
- SVG: `../../diagrams/domains/pharmacyos_erd_pharmacy_operations.svg`

## Relationship Coverage

- Tables: 5
- Columns: 41
- Internal foreign keys: 5
- External foreign key references: 3

## External Relationships

- `inventory_movements.product_id` references `products.product_id`
- `sale_items.product_id` references `products.product_id`
- `stock_lots.product_id` references `products.product_id`

## Interpretation

The diagram displays actual PostgreSQL columns and declared foreign key relationships within this domain.
External foreign key references are documented separately and are not drawn as internal domain relationships.
Composite primary keys are marked on every participating column.
