# PharmacyOS Intermediate Data Warehouse Layer

**Status:** Implemented and validated
**Implementation date:** 2026-12-17
**Database:** `pharmacyos`
**PostgreSQL:** 17.11
**dbt Core:** 1.11.17
**dbt PostgreSQL adapter:** 1.11.0

## Purpose

The intermediate layer combines source-aligned staging relations into reusable, evidence-preserving datasets. It prepares analytical relationships without changing the semantics or records of the existing `public` source tables.

The layer currently contains four dbt models, all materialized as PostgreSQL views in the `intermediate` schema:

1. `int_product_package`
2. `int_dailymed_label_product`
3. `int_rxnorm_package_match`
4. `int_rxclass_membership`

## Verified implementation results

- 4 of 4 intermediate models were created successfully (`PASS=4`, `WARN=0`, `ERROR=0`, `SKIP=0`).
- 20 of 20 intermediate tests passed (`PASS=20`, `WARN=0`, `ERROR=0`, `SKIP=0`, `NO-OP=0`).
- All four model grains are unique and contain no null grain keys.
- Total intermediate row count: 594,581.
- The staging layer remains present with 21 views; its 161 tests previously passed with no warnings or errors.
- The physical source schema remains unchanged: 21 public tables and 0 public views.

See `INTERMEDIATE_LAYER_IMPLEMENTATION_REPORT.md` for the model-level execution evidence and limitations.

## Layer boundaries

- **Source (`public`):** Existing integrated source tables. Read-only from the analytical transformation perspective.
- **Staging (`staging`):** 21 source-aligned dbt views with explicit projections.
- **Intermediate (`intermediate`):** Four validated join/evidence views.
- **Core (`core`):** Schema exists; core models have not yet been deployed.
- **Marts (`marts`):** Schema exists; marts have not yet been deployed.

## Models intentionally not deployed

- `int_product_ingredient`: blocked until canonical ingredient identity and source mappings are reviewed and approved.
- `int_provider_taxonomy`: remains review-required. The 2,303 providers without a primary taxonomy association must remain explicitly identifiable; no primary taxonomy is inferred.
- `int_sales_line` and `int_inventory_movement`: blocked because the operational source tables were confirmed empty. Empty tables do not provide evidence that business semantics have been validated.

## Important evidence limitations

- DailyMed exact NDC matching and `document_id` versus product `spl_id` comparison are separate evidence dimensions. They must not be presented as equivalent corroboration.
- RxNorm package matching retains source assertion fields and evidence metadata. A raw NDC equality check is not proof of normalized NDC equivalence.
- RxClass has 327 membership rows for the documented stratified sample. This is not complete coverage of the full RxCUI assessment population.

## Next steps

1. Preserve the current staging and intermediate model versions and execution logs.
2. Review the core-model source columns, key grains, and relationship semantics.
3. Implement only core models whose identity rules are approved.
4. Keep canonical ingredient models blocked until mapping evidence and governance are approved.
5. Define mart grains, KPIs, filters, and consumers before writing mart SQL.
6. Continue assigning quality controls to their designated owners: PostgreSQL constraints, Soda source contracts, dbt transformed-model tests, Great Expectations batch-level checks, and pytest Python logic.

## Evidence files

- dbt project: `implementation/dbt/`
- Intermediate SQL: `implementation/dbt/models/intermediate/`
- Intermediate deployment log: `implementation/data_warehouse/audit/DBT_INTERMEDIATE_DEPLOYMENT_20261217_123557.log`
- Staging test log: `implementation/data_warehouse/audit/DBT_STAGING_TESTS_20261217_123315.log`
- Migration 001 execution record: `implementation/data_warehouse/audit/`

The execution log paths above are recorded from the completed run. Keep these logs immutable; create a new dated log for future runs.
