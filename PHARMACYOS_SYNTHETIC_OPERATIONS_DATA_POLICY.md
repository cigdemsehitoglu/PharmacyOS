# PharmacyOS Synthetic Operational Data — Implementation Policy

## Objective

Populate the five operational tables with clearly identified synthetic demonstration records so that inventory, supplier, stock-movement, and sales-line workflows can be tested without claiming access to real pharmacy transactions.

## Target relations

- `public.suppliers`
- `public.stock_lots`
- `public.inventory_movements`
- `public.sales`
- `public.sale_items`

These tables were empty in the December 16, 2026 baseline. Their current row counts must be rechecked before any write.

## Data provenance

The synthetic operational dataset is not derived from FDA, DailyMed, NPPES, RxNorm, or RxClass. Those sources do not contain the pharmacy-specific supplier, stock-receipt, sales, or inventory-movement events required to populate these relations.

The dataset may reference existing `products` rows as pharmaceutical product master data. The product reference is public-source data; the supplier, lot, sales, and movement events are synthetic.

## Required behavior

1. Inspect the live schema, all column types and defaults, all primary/foreign keys, check constraints, and indexes.
2. Verify the connected database name and role before any write.
3. Confirm that all five target relations are still empty, or use a separate demonstration database.
4. Use fictional supplier records and synthetic transaction references.
5. Keep lot, sale, sale-item, and movement quantities internally consistent.
6. Reconcile opening quantity + receipts - sales +/- adjustments = ending quantity for each lot.
7. Use deterministic generation and a versioned seed manifest.
8. Insert through one controlled transaction and abort on any validation failure.
9. Do not truncate or delete rows.
10. Do not add columns or change the `public` schema without a separately reviewed migration.

If the physical schema does not provide a reliable synthetic-origin marker, do not mix the synthetic records with real operational records in the canonical database. Use an isolated demo database and retain a sidecar manifest containing the seed version and generated identifiers.

## Reporting restrictions

Every report using these rows must display `Synthetic Demonstration Data`. These rows may demonstrate technical joins, inventory arithmetic, validation rules, and dashboard interactions. They must not be used to make claims about actual pharmacy demand, market share, sales, consumption, supplier performance, or inventory turnover.

## Current execution status

- Synthetic data generation: pending physical-schema preflight.
- Database writes: not performed by the documentation patch.
- Required next evidence: operational schema preflight output and approved seed manifest.
