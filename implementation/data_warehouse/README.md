# PharmacyOS Data Warehouse

## Target architecture

`Existing PostgreSQL sources -> staging -> intermediate -> core -> marts -> reporting`

The source layer remains read-only from the analytical implementation's perspective. Transformations are implemented in dbt and materialized into dedicated analytical schemas only after migration review.

## Current verified implementation state

- 21 physical source tables were inventoried in the December 16, 2026 baseline.
- 21 staging models and 4 intermediate models are defined in dbt.
- dbt parse succeeded with 25 models and 181 tests.
- The four implemented intermediate joins passed the read-only cardinality review: 594,581 source rows and 594,581 joined rows, with no duplicate model keys or missing joined records in the checked relationships.
- No dbt model has been run against PostgreSQL and no migration has been executed.

## Important limitations

- Ingredient canonicalization remains blocked pending approved identity mappings.
- Sales, sale-items, stock-lots, inventory-movements, and suppliers were confirmed empty; operational transformations must remain blocked until source data exists and semantics are reviewed.
- RxClass membership currently represents a stratified sample, not complete RxCUI population coverage.
- NPPES providers without a primary taxonomy association must remain identifiable; do not assign one automatically.

See `architecture/` and `catalog/model_registry.csv` for the design contracts and model status inventory.
