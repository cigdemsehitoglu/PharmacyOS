# PharmacyOS Analytical Data Architecture

## Layers

1. **Source** — existing `public` PostgreSQL tables. Preserve source identifiers, source semantics, and source records.
2. **Staging** — source-aligned projections, type/name normalization, and explicit column selection. No business identity inference.
3. **Intermediate** — reusable joins and evidence preparation. Preserve relationship grain and source provenance.
4. **Core** — conformed entities and bridges. Only publish canonical identities when mappings and ownership rules are approved.
5. **Marts** — analytical products for product 360, composition, NDC reconciliation, DailyMed coverage, RxNorm terminology, provider directory, and source quality.

## Current dbt state

The dbt project currently contains 21 staging views and four intermediate views. Their SQL definitions have passed `dbt parse`; that does not mean they have been built in PostgreSQL. Core and marts remain design targets.

## Governance rules

- Never update, delete, truncate, or alter existing source tables as part of analytical transformations.
- Keep source keys and provenance columns available through intermediate models where appropriate.
- Do not equate an exact NDC relationship with SPL document-identifier corroboration.
- Do not describe the five-query RxClass sample as complete source coverage.
- Keep pharmacy operations separate from pharmaceutical reference-data analytics.
- Record source release/version and match method wherever cross-source assertions are presented.
