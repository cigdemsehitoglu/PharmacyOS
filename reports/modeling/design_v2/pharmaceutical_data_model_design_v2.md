# PharmacyOS — Pharmaceutical Data Model Design v2

## 1. Design Objective

Extend the existing v1 pharmaceutical data model with:

- RxClass classification intelligence.
- Pharmacy operational workflows.
- Procurement and returns.
- Prescription management.
- Staff and cash register operations.
- Analytical reporting layers.

## 2. V1 Preservation

Original v1 directory:

E:\Projects\pharmacy-management-system\reports\modeling\design_v1

Files detected: 17

V1 artifacts are not overwritten or modified by this cell.

## 3. Existing Database

Previously established database tables are preserved:

- products
- drug_ingredients
- product_packages
- suppliers
- stock_lots
- sales
- sale_items
- inventory_movements

The complete existing database inventory must be reconciled
before implementing additional physical tables.

## 4. Architecture

staging -> intermediate -> core -> marts

Raw source data remains separate from normalized and operational
business entities.

## 5. RxClass Integration

API:
https://rxnav.nlm.nih.gov/REST/rxclass

Previously recorded evidence:

- Classification records: 22,667
- Source-version records: 10
- Membership records: 327
- Stratified RxCUI sample queries: 5

Sample validation:
PENDING_EVIDENCE

Live API status:
LIVE_CHECK_UNAVAILABLE

Important limitation:

The five-query sample is not full coverage of the 13,362-RxCUI
assessment population. Full coverage must not be claimed.

## 6. RxClass Target Entities

- rxclass_sources
- rxclass_classes
- rxclass_class_memberships
- rxclass_relationships
- rxclass_classification_mart

## 7. Pharmacy Operations

- pharmacies
- pharmacy_staff
- prescriptions
- prescription_items
- customers
- suppliers
- purchase_orders
- purchase_order_items
- returns
- pharmacy_shifts
- cash_register_sessions
- pharmacy_operations_mart

## 8. Design Principles

1. Preserve source-level provenance.
2. Maintain source-specific classification identifiers.
3. Avoid destructive modifications to existing source tables.
4. Separate transactional and analytical workloads.
5. Preserve product identity across FDA, DailyMed and RxNorm.
6. Keep prescription and customer information access-controlled.
7. Use auditable operational transactions.
8. Validate entity grain and relationship cardinality before DDL.

## 9. Implementation Status

This is a logical design extension, not a production migration.

No PostgreSQL tables, columns, constraints or records were
created or modified by this cell.

## 10. Generated Artifacts

- entity_grain_matrix_v2.csv
- rxclass_source_versions_v2.csv
- rxclass_validation_v2.json
- pharmacy_operations_scope_v2.csv
- logical_erd_v2.mmd
- pharmaceutical_data_model_design_v2.md

Generated at: 2026-12-16T15:58:55.973953+00:00