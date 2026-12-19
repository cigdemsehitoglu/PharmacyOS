# PharmacyOS Pharmaceutical Data Modeling

**Version:** 1.0
**Workstream:** Pharmaceutical Intelligence Research
**Status:** Initial design and source mapping completed
**Database changes:** None

## 1. Design Scope

This design covers pharmaceutical products, packages, ingredients,
DailyMed labels, FDA-RxNorm reconciliation, terminology data,
healthcare providers, and supplier master data.

## 2. Design Inventory

- Entities documented: 14
- Relationships documented: 15
- Modeling gaps registered: 11
- Source-to-target mappings: 15
- Existing entity records: 8,017,359

## 3. Existing Physical Model

The current-state ERD contains verified physical foreign-key relationships.
RxNorm terminology endpoint references that do not have physical foreign
keys must be validated separately.

## 4. Target Conceptual Model

The target conceptual model distinguishes:

- Product identity and package identity.
- Canonical ingredient identity and product-ingredient associations.
- Raw and normalized NDC identifiers.
- Manufacturer organizations and supplier organizations.
- SPL labels and product-label associations.
- Relationship evidence and reconciliation outcomes.
- RxNorm concepts, atoms, attributes, relationships, and NDC assertions.

Proposed entities are conceptual additions only. They are not implemented
database tables.

## 5. Verified Reconciliation Results

### FDA and DailyMed

- Relationships inspected: 426
- Exact product NDC matches: 426
- NDC mismatches: 0
- Document ID corroboration only: 315
- Both SPL identifiers corroborated: 5
- Neither SPL identifier corroborated: 106

### FDA and RxNorm

- Package crosswalk records: 336,580
- Consistent package-product links: 336,580
- Inconsistent links: 0
- MTHSPL evidence records: 172,503
- RXNORM evidence records: 164,077

## 6. Important Design Gaps

- **GAP-001 — Ingredient identity:** Evaluate canonical ingredient identifiers and source mappings. Status: OPEN.
- **GAP-002 — NDC identity:** Define raw value, segments, normalized value, and normalization version. Status: OPEN.
- **GAP-003 — Manufacturer identity:** Design organization identity and organization-role relationships. Status: OPEN.
- **GAP-004 — Supplier identity:** Keep supplier separate from manufacturer; assess future source availability. Status: OPEN.
- **GAP-005 — DailyMed evidence:** Design evidence source, matching rule, version, and relationship status. Status: OPEN.
- **GAP-006 — Combination products:** Validate ingredient identity, strength, and combination-product coverage. Status: OPEN.
- **GAP-007 — RxNorm relationship integrity:** Add source-aware logical and model-level relationship tests. Status: OPEN.
- **GAP-008 — NPPES primary taxonomy:** Validate primary taxonomy consistency and accepted values. Status: OPEN.
- **GAP-009 — Package-product consistency:** Retain the verified consistency rule as an automated model test. Status: VALIDATED.
- **GAP-010 — Analytical model layers:** Design staging, intermediate, core, and mart transformations. Status: OPEN.
- **GAP-011 — RxClass integration:** Verify source coverage and design therapeutic classification mapping. Status: OPEN.

## 7. Implementation Architecture

1. Source layer: preserve integrated source tables.
2. Staging layer: standardize source-specific attributes.
3. Intermediate layer: resolve identifiers and prepare relationships.
4. Core layer: establish reusable canonical entities and associations.
5. Mart layer: provide analytical datasets for reporting.

## 8. Governance

- Existing production source tables remain unchanged.
- New transformations must be reproducible and reviewable.
- Every cross-source relationship must retain source evidence.
- Direct source assertions must not automatically be labeled
  clinically confirmed.
- Great Expectations remains optional.
- Power BI and HTML reporting remain portfolio deliverables.

## 9. Next Workstream

Complete NDC identity design, canonical ingredient identity,
manufacturer organization modeling, DailyMed relationship evidence,
and source-to-target validation before implementing core transformations.
