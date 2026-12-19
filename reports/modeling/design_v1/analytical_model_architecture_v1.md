# PharmacyOS Analytical Data Architecture

**Version:** 1.0
**Workstream:** Pharmaceutical Intelligence Research
**Status:** Architecture design completed; implementation pending

## 1. Architecture Layers

### Source Layer
Existing PostgreSQL integrated source tables remain unchanged.
This layer preserves source-level data and identifiers.

### Staging Layer
Source-specific models standardize names, dates, types, identifiers,
and source metadata without changing source semantics.

### Intermediate Layer
Intermediate models prepare product-package relationships,
product composition, DailyMed evidence, RxNorm package matches,
ingredient candidates, and NPPES taxonomy relationships.

### Core Layer
Core models establish reusable entities and relationship bridges.
Canonical ingredient identity remains blocked until source mappings
have been reviewed and approved.

### Mart Layer
Analytical marts support product intelligence, NDC reconciliation,
label coverage, ingredient composition, RxNorm terminology,
provider exploration, and quality reporting.

## 2. Materialization Policy

- Staging models: views by default.
- Intermediate models: views initially; evaluate tables for expensive
  transformations after performance measurement.
- Core models: views initially where practical; use tables or
  incremental models only when justified by volume and refresh strategy.
- Large RxNorm sources must be evaluated for incremental processing.
- No materialization decision should compromise reproducibility.

## 3. Proposed Analytical Marts

1. mart_product_360
2. mart_product_composition
3. mart_ndc_reconciliation
4. mart_dailymed_label_coverage
5. mart_rxnorm_terminology
6. mart_provider_directory
7. mart_source_quality

## 4. Model Dependencies

The product marts depend on FDA product and package staging.
Composition analytics depend on ingredient source associations.
Canonical ingredient analytics depend on reviewed RxNorm mappings.
DailyMed analytics depend on product-label evidence classification.
RxNorm analytics depend on concept, atom, attribute and relationship staging.
Provider analytics remain a separate provider domain.

## 5. Data Quality Ownership

PostgreSQL owns foundational database constraints.
Soda owns source contracts and source-level quality monitoring.
dbt owns transformed model tests.
pytest owns Python transformation and matching logic tests.

The same control must not be independently owned by multiple tools.

## 6. Implementation Dependencies

- Ingredient identity confirmation before canonical ingredient core models.
- NDC rule versioning before normalization implementation.
- DailyMed provenance design before relationship evidence implementation.
- RxClass source discovery before therapeutic classification marts.
- dbt environment and PostgreSQL adapter compatibility review before installation.

## 7. Reporting Deliverables

- Standalone HTML quality dashboard.
- Excel quality scorecard.
- Power BI analytical report.
- Model reconciliation and coverage reports.
- Technical documentation and ERDs.

## 8. Governance

This document defines the target architecture only.
No dbt project, production transformation, database table,
or source ETL process is created or modified by this design exercise.
