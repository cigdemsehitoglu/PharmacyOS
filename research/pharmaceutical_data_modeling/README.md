# Pharmaceutical Data Modeling

**Project:** PharmacyOS
**Workstream:** Pharmaceutical Intelligence Research
**Status:** PLANNED — PREPARATION DOCUMENTATION ONLY
**Current Phase:** Advanced Data Quality finalization required before Research execution

## 1. Overview

The Pharmaceutical Data Modeling workstream aims to establish a reliable, normalized, traceable, and analytics-ready data model for pharmaceutical information.

The objective is to distinguish pharmaceutical entities correctly, preserve source-level evidence, represent complex relationships, and provide reusable analytical data models.

This workstream will build upon the existing PharmacyOS PostgreSQL infrastructure without compromising the existing source integration and ETL processes.

## 2. Objectives

- Separate drug products, NDC identifiers, packages, ingredients, labels, and organizations.
- Define the correct data grain and keys for each entity.
- Model one-to-many and many-to-many relationships.
- Represent combination drugs with multiple active ingredients.
- Preserve multiple packages and label relationships per product.
- Establish evidence-based FDA–DailyMed reconciliation.
- Distinguish direct source assertions, confirmed relationships, candidate matches, and unresolved relationships.
- Create reusable analytical models for downstream reporting and intelligence applications.

## 3. Data Sources

The initial model will consider the five integrated data sources:

| Source | Primary modeling contribution |
|---|---|
| FDA openFDA / NDC | Drug products and package identifiers |
| DailyMed / SPL | Drug labels and label relationships |
| CMS NPPES | Pharmacy organization and provider information |
| NLM RxNorm | Standardized drug concepts and NDC crosswalks |
| NLM RxClass | Therapeutic and pharmacological classification relationships |

Source coverage and limitations must be preserved. No source relationship will automatically be treated as a clinically verified match.

## 4. Proposed Architecture

The target architecture will follow a layered approach:

1. **Source Layer:** Existing integrated source tables.
2. **Staging Layer:** Source-specific standardization and preparation.
3. **Intermediate Layer:** Normalization, identity resolution, and relationship preparation.
4. **Core Layer:** Central pharmaceutical entities and relationships.
5. **Mart Layer:** Reusable analytical datasets.

Existing source tables will be preserved. New modeling layers will be introduced through controlled and documented changes.

## 5. Core Data Domains

The proposed logical model includes:

- Drug Product
- Drug Package
- Ingredient
- Product–Ingredient Relationship
- SPL Label
- Product–Label Relationship
- Organization
- Organization Role
- Product–RxNorm Relationship
- Relationship Evidence

Final entity definitions, keys, cardinalities, and source mappings will be established after inspection of the existing database schema.

## 6. Relationship and Evidence Principles

Every important cross-source relationship should retain:

- Source system and source record identifier.
- Original source identifier and normalized identifier, where applicable.
- Matching rule and rule version.
- Source archive version or API evidence.
- Relationship status.
- Validation timestamp and review notes, where applicable.

Proposed match statuses:

- `DIRECT_SOURCE_ASSERTION`
- `CONFIRMED`
- `CANDIDATE`
- `AMBIGUOUS`
- `UNMATCHED`
- `REJECTED`
- `SUPERSEDED`

A direct source assertion must not automatically be represented as an independently verified clinical relationship.

## 7. NDC Modeling Principles

NDC values must retain their original source representation.

The model should distinguish:

- Original NDC value.
- Labeler, product, and package segments.
- Segment lengths and source format.
- Normalized representations.
- Normalization method and version.

Ten-digit FDA source identifiers and eleven-digit billing-format representations must not be conflated. The model should remain extensible for future NDC format changes.

## 8. Technology Stack

| Technology | Responsibility |
|---|---|
| PostgreSQL | Relational database and core data integrity |
| Python | Source normalization, entity resolution, and specialized transformations |
| pytest | Unit and integration testing |
| Soda | Existing source-level data quality controls |
| dbt Core / dbt-postgres | SQL transformations and analytical model tests |
| SQLFluff | SQL code consistency and linting |
| Power BI | Interactive analytical reporting |
| HTML | Standalone data exploration and validation dashboards |

Great Expectations will remain optional and will only be evaluated if a clearly identified requirement is not adequately covered by existing tools.

## 9. Implementation Sequence

1. Inspect the existing database schema and constraints.
2. Define entity grain, candidate keys, and relationship cardinalities.
3. Prepare conceptual, logical, and physical data models.
4. Define NDC normalization and source identity policies.
5. Design core entities and relationship tables.
6. Implement controlled SQL transformations.
7. Validate FDA–DailyMed and RxNorm relationships.
8. Build reusable analytical marts.
9. Produce validation reports and analytical dashboards.

## 10. Quality and Acceptance Criteria

The workstream will be considered complete when:

- Every core entity has a documented grain and key.
- Product, package, ingredient, and label relationships are represented correctly.
- Combination products retain all relevant ingredient relationships.
- Source evidence is traceable.
- Ambiguous and unresolved relationships are explicitly identified.
- Data integrity and model tests pass or have documented exceptions.
- Transformations are reproducible and safe to rerun.
- Analytical models are documented and reusable.
- Power BI and HTML reporting outputs are prepared.
- Performance and reconciliation results are documented.

## 11. Deliverables

- Conceptual, logical, and physical ERDs.
- Entity grain matrix.
- Source-to-target mapping.
- Data dictionary.
- Controlled database migrations.
- Reusable transformation models.
- Automated model validation tests.
- FDA–DailyMed reconciliation report.
- RxNorm relationship validation report.
- Analytical marts.
- Power BI report and HTML dashboard.
- Final technical documentation.

## 12. Project Governance

This directory initially contains preparation and design documentation only.

No new core database tables, dbt models, or production transformations should be implemented until:

1. Advanced Data Quality has been formally closed.
2. The user has explicitly approved the transition to Pharmaceutical Intelligence Research.
3. The existing schema and source integration constraints have been inspected.

All schema changes must be documented, reviewable, and reproducible.

**Current status: PLANNED — NOT STARTED.**