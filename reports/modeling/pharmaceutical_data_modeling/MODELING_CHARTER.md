# Pharmaceutical Data Modeling Charter

**Project:** PharmacyOS
**Workstream:** Pharmaceutical Data Modeling
**Document Status:** Preparation
**Version:** 1.0
**Date:** 2026-12-16

---

## 1. Purpose

This document defines the scope, principles, governance, and preparation
standards for the PharmacyOS Pharmaceutical Data Modeling workstream.

The objective is to establish a consistent, traceable, and extensible
analytical data architecture while preserving existing source data and
database structures.

This document is a modeling preparation artifact. It does not authorize
physical database implementation.

## 2. Current Status and Approval Boundary

The Advanced Data Quality workstream has been accepted as:

**PASS WITH LIMITATIONS**

The Pharmaceutical Data Modeling preparation phase has been approved.

The currently authorized activities are limited to:

- Preparing modeling documentation.
- Defining entity grains and relationships.
- Preparing source-to-target mappings.
- Preparing a logical data dictionary.
- Performing a later read-only inspection of existing database metadata.
- Finalizing ERDs using verified database evidence.

The following activities are not authorized by this document:

- Database schema modifications.
- Creating or altering PostgreSQL tables.
- Creating migrations.
- Implementing dbt models.
- Executing new ETL transformations.
- Modifying source data or existing production records.
- Changing existing V1 or V2 design artifacts.

Any physical implementation requires separate explicit approval.

## 3. Modeling Principles

The data model must follow these principles:

1. Preserve existing source-level identifiers and source semantics.
2. Keep raw source values traceable.
3. Separate source assertions from confirmed cross-source relationships.
4. Distinguish drug products from drug packages.
5. Distinguish source ingredient names from canonical ingredient identities.
6. Distinguish manufacturers from suppliers.
7. Preserve raw and normalized NDC values.
8. Retain source release and provenance information where available.
9. Avoid destructive deduplication of source records.
10. Make transformations reproducible and reviewable.
11. Validate entity grain and relationship cardinality before implementation.
12. Keep operational transactional data separate from analytical workloads.

## 4. Target Architecture

The target analytical architecture consists of four layers.

### 4.1 Source Layer

Existing PostgreSQL integrated source tables remain unchanged.

This layer preserves source-level records, identifiers, and original semantics.

### 4.2 Staging Layer

Source-specific models standardize:

- Names
- Dates
- Data types
- Identifiers
- Source metadata

Staging must not silently change the meaning of source data.

Views are the default materialization candidate.

### 4.3 Intermediate Layer

Intermediate models prepare reusable transformations, including:

- Product-package relationships
- Product ingredient associations
- DailyMed relationship evidence
- RxNorm package matching evidence
- Ingredient identity candidates
- NPPES taxonomy relationships
- RxClass classification relationships

Views are the initial materialization candidate. Tables may be considered only
when measured performance or technical requirements justify them.

### 4.4 Core Layer

The core layer contains reusable business entities and relationship models.

Candidate models include:

- `dim_drug_product`
- `dim_drug_package`
- `dim_ingredient_concept`
- `dim_spl_label`
- `dim_rxnorm_concept`
- `dim_healthcare_provider`
- `bridge_product_ingredient`
- `bridge_product_label`
- `bridge_package_rxnorm`
- `bridge_provider_taxonomy`

Canonical ingredient models remain blocked until ingredient identity and
source mappings have been reviewed and approved.

Views are the initial materialization candidate where practical.

### 4.5 Marts Layer

The analytical marts are designed to support reporting and pharmaceutical
intelligence.

Candidate marts:

- `mart_product_360`
- `mart_product_composition`
- `mart_ndc_reconciliation`
- `mart_dailymed_label_coverage`
- `mart_rxnorm_terminology`
- `mart_provider_directory`
- `mart_source_quality`
- `rxclass_classification_mart`

Operational reporting may be developed separately from pharmaceutical
reference-data analytics.

## 5. Modeling Scope

### 5.1 Pharmaceutical Domain

- Drug products
- Drug packages
- Product ingredient associations
- Ingredient identity
- NDC identity and normalization
- Manufacturer organization identity
- Supplier master data

### 5.2 DailyMed Domain

- SPL labels
- SPL label versions
- Product-label associations
- Label relationship evidence
- Source provenance
- Relationship match status

### 5.3 RxNorm Domain

- RxNorm concepts
- RxNorm atoms
- RxNorm attributes
- RxNorm relationships
- RxNorm NDC assertions
- FDA package reconciliation evidence

### 5.4 RxClass Domain

- Classification sources
- Classification classes
- Class memberships
- Classification relationships
- Source-version metadata

RxClass integration remains subject to source coverage and evidence review.

### 5.5 Provider Domain

- Healthcare providers
- Provider taxonomy associations
- Primary taxonomy validation

### 5.6 Pharmacy Operations Domain

The following entities are proposed for a future operational scope:

- Pharmacies
- Pharmacy staff
- Prescriptions
- Prescription items
- Customers
- Suppliers
- Purchase orders
- Purchase order items
- Returns
- Pharmacy shifts
- Cash register sessions

These are proposed entities and must not be interpreted as existing
implemented tables unless verified by database inspection.

## 6. Key Modeling Decisions

### 6.1 Product and Package Identity

A drug product and its package represent different grains.

One product may have multiple packages. Package-level identifiers must not
be treated as product-level identifiers.

### 6.2 Ingredient Identity

Source ingredient names are not automatically canonical ingredient identities.

Canonical identity requires reviewed source mappings and an approved
identity-resolution policy.

### 6.3 NDC Identity

The model must preserve:

- Raw NDC
- NDC segments, where available
- Normalized NDC
- Normalization rule or version

Normalization must not erase the original source value.

### 6.4 Manufacturer and Supplier

Manufacturer organization identity and supplier identity are separate concepts.

A manufacturer must not automatically be treated as a supplier.

The existing supplier table is reported as empty. A supplier source feed has
not yet been confirmed.

### 6.5 DailyMed Relationship Evidence

A product-label relationship must preserve the evidence used to establish it.

An exact NDC match, document identifier corroboration, and SPL identifier
corroboration are distinct evidence types.

A source assertion must not automatically be described as clinically confirmed.

### 6.6 RxNorm Relationships

RxNorm concept and atom identifiers must remain distinct.

RXCUI identifies a concept. RXAUI identifies an atom.

Relationship endpoints require logical and model-level validation even when
physical foreign keys are not present.

### 6.7 RxClass

RxClass classification identifiers and source versions must retain their
source context.

The available sample evidence does not establish full population coverage.

## 7. Relationship Status Vocabulary

The following statuses are proposed for relationship evidence:

- `DIRECT_SOURCE_ASSERTION`
- `CONFIRMED`
- `CANDIDATE`
- `AMBIGUOUS`
- `UNMATCHED`
- `REJECTED`
- `SUPERSEDED`

These values are a proposed logical vocabulary. They are not evidence of
existing database enum values or constraints.

## 8. Data Quality Ownership

Quality checks should have clear ownership to avoid unnecessary duplication.

| Layer / Component | Primary Responsibility |
|---|---|
| PostgreSQL constraints | Physical integrity where already implemented |
| Soda | Source contracts and source-level quality checks |
| dbt tests | Transformed model and relationship validation |
| pytest | Python transformation and matching logic |
| Analytical reports | Reconciliation, coverage, and quality visibility |

Physical constraints and dbt tests are not to be implemented during this
preparation phase.

## 9. Known Modeling Gaps

| Gap ID | Description | Status |
|---|---|---|
| GAP-001 | Canonical ingredient identity and source mappings | OPEN |
| GAP-002 | Raw, segmented, normalized, and versioned NDC identity | OPEN |
| GAP-003 | Manufacturer organization identity and roles | OPEN |
| GAP-004 | Supplier identity and source feed confirmation | OPEN |
| GAP-005 | DailyMed relationship evidence and provenance | OPEN |
| GAP-006 | Combination-product ingredient identity and coverage | OPEN |
| GAP-007 | RxNorm relationship endpoint validation | OPEN |
| GAP-008 | NPPES primary taxonomy validation | OPEN |
| GAP-009 | Package-product consistency | VALIDATED |
| GAP-010 | Staging, intermediate, core, and mart implementation | OPEN |
| GAP-011 | RxClass source coverage and integration | OPEN |

## 10. Reporting Deliverables

The intended analytical and documentation portfolio includes:

- HTML dashboard
- Excel data quality scorecard
- Power BI dashboard and report
- Reconciliation reports
- Coverage reports
- Data dictionaries
- Entity-grain documentation
- Source-to-target mappings
- Conceptual, logical, and physical ERDs

Power BI is a planned deliverable and must remain in the portfolio release plan.

## 11. Validation and Evidence

Modeling decisions must distinguish:

- Verified physical database evidence
- Historical validation evidence
- Source-level assertions
- Proposed logical design
- Pending validation

Historical quality results must not be represented as fresh validation
unless the relevant checks are rerun.

## 12. Next Steps

1. Complete the four modeling preparation documents.
2. Perform a read-only inspection of all existing database tables.
3. Reconcile the entity-grain matrix with actual database metadata.
4. Validate physical keys, columns, data types, and relationships.
5. Finalize conceptual, logical, and physical ERDs.
6. Review unresolved modeling gaps.
7. Submit a separate implementation proposal for approval.

## 13. Governance Statement

This charter defines the modeling preparation scope only.

It does not authorize database changes, migrations, dbt implementation,
ETL execution, or modification of existing source and production data.

Existing V1 and V2 design artifacts must remain preserved.