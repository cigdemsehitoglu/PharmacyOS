# Data Validation & Quality

## Overview

This directory contains the SQL-based data validation and quality assessment procedures developed for PharmacyOS.

The purpose of this phase is to evaluate the structural integrity, consistency, completeness, and reliability of pharmaceutical and healthcare datasets integrated into the PostgreSQL database.

All validation queries in this directory are designed for read-only analysis. They identify potential data quality issues without modifying source records.

## Validation Scope

The validation process covers the following areas:

| Area | Description |
|---|---|
| Table Counts | Record counts across database tables |
| Primary Keys | Verification of primary key constraints |
| Foreign Keys | Inspection of foreign key relationships |
| Duplicate Records | Identification of duplicate NDCs, package NDCs, and other potential duplicates |
| NULL Analysis | Assessment of missing and incomplete values |
| Orphan Records | Detection of records without valid parent references |
| Business Rules | Validation of selected database business rules |
| Product–Ingredient Integrity | Assessment of product-to-ingredient relationships |
| DailyMed Relationships | Validation of product-to-label associations |
| Anomaly Investigation | Review of unusual ingredient distributions and missing ingredient records |

## Validation Scripts

| File | Purpose |
|---|---|
| `table_counts.sql` | Counts records across the database tables |
| `primary_key_checks.sql` | Checks primary key coverage |
| `foreign_key_checks.sql` | Inspects foreign key constraints and relationships |
| `orphan_records.sql` | Identifies orphan records |
| `duplicate_checks.sql` | Investigates duplicate identifiers and potential duplicate records |
| `null_checks.sql` | Measures missing and NULL values |
| `business_rules.sql` | Tests selected business rules |
| `product_ingredient_checks.sql` | Evaluates product–ingredient relationships and coverage |
| `ingredient_anomaly_checks.sql` | Investigates unusual ingredient counts and missing ingredient patterns |
| `missing_ingredient_review.sql` | Reviews products without associated ingredient records |
| `dailymed_missing_ingredient_review.sql` | Investigates products without ingredients that have DailyMed label associations |
| `dailymed_schema_inspection.sql` | Inspects DailyMed table structures and relationships |
| `final_validation_summary.sql` | Consolidates key validation metrics into a final report |

## Database Overview

The validation process covered 12 PostgreSQL tables.

### Pharmaceutical and Healthcare Data

| Table | Records |
|---|---:|
| `products` | 136,485 |
| `drug_ingredients` | 218,460 |
| `product_packages` | 257,248 |
| `dailymed_labels` | 303 |
| `dailymed_label_products` | 426 |
| `nppes_providers` | 112,753 |
| `nppes_provider_taxonomies` | 187,237 |

### Operational Tables

| Table | Records |
|---|---:|
| `suppliers` | 0 |
| `stock_lots` | 0 |
| `sales` | 0 |
| `sale_items` | 0 |
| `inventory_movements` | 0 |

The operational tables are part of the database schema but do not yet contain operational records. Therefore, their business workflows have not been validated using real transaction data.

## Key Validation Results

### 1. Structural Integrity

- All 12 tables have primary keys.
- 13 foreign key relationships were inspected.
- No orphan ingredient records were detected.
- No orphan DailyMed product-label relationships were detected.
- No orphan records were identified in the completed relationship checks.

### 2. Duplicate Analysis

- Duplicate product NDC groups: 0
- Duplicate package NDC groups: 0

Repeated product names were identified as review candidates. Repeated names are not automatically considered errors because multiple products may share generic or ingredient-related names.

### 3. Missing Value Analysis

| Field | Missing Records |
|---|---:|
| `products.ndc` | 0 |
| `products.product_name` | 0 |
| `products.manufacturer` | 0 |
| `products.generic_name` | 3 |
| `products.brand_name` | 20,752 |
| `products.strength` | 136,485 |

The missing `brand_name` values may reflect source-data characteristics.

The `products.strength` field is NULL for all product records. However, ingredient strength information is stored separately in `drug_ingredients`. This requires consideration of the database's data model rather than automatically classifying every product as invalid.

### 4. Product–Ingredient Relationship Analysis

| Metric | Result |
|---|---:|
| Total products | 136,485 |
| Products with ingredients | 133,919 |
| Products without ingredients | 2,566 |
| Ingredient coverage | 98.12% |
| Orphan ingredient records | 0 |

Products without ingredient records were investigated further.

Of the 2,566 products without ingredients:

- 2,563 have the dosage form `KIT`.
- 3 have non-KIT dosage forms and require additional review.

Products with unusually high ingredient counts were also identified for further semantic investigation.

These findings are treated as review candidates rather than confirmed data errors.

### 5. DailyMed Investigation

Products without ingredient records but linked to DailyMed labels were investigated.

The investigation identified 13 product records with DailyMed associations.

The relevant label metadata was successfully retrieved using the following relationship:

`dailymed_label_products.set_id → dailymed_labels.set_id`

The investigation also confirmed that DailyMed label metadata includes document identifiers, titles, publication dates, manufacturers, categories, and source filenames.

The complete label content has not yet been validated against every ingredient record. Consequently, these findings remain candidates for future ETL and source-data investigation.

## Known Limitations and Follow-up Items

The following items remain open for future investigation:

1. Review the three products with missing `generic_name` values.
2. Investigate the 2,566 products without ingredient associations.
3. Review products with unusually high ingredient counts.
4. Investigate whether missing ingredient information originates from source data, transformation logic, or product-kit representation.
5. Review DailyMed source documents to improve ingredient extraction and matching.
6. Evaluate operational business rules after suppliers, stock lots, sales, and inventory movement records become available.

No missing ingredient records were artificially generated or inserted during validation.

## Execution

Run an individual SQL validation script from the project root:

```powershell
& "C:\Program Files\PostgreSQL\17\bin\psql.exe" -P pager=off -U postgres -h localhost -d pharmacyos -f database/validation/final_validation_summary.sql
```

Replace `final_validation_summary.sql` with the desired SQL filename to execute another validation script.

## Phase 2 Conclusion

The Phase 2 validation process established a baseline assessment of the PharmacyOS database.

The database demonstrated:

- Complete primary key coverage across all 12 tables.
- No detected orphan ingredient records.
- No detected orphan DailyMed product-label relationships.
- No duplicate product NDC or package NDC groups.
- 98.12% product-to-ingredient coverage.

Several completeness and semantic consistency issues were documented for future investigation.

**Phase 2 — Data Validation & Quality: Completed.**

The next development phase is:

**Phase 3 — Data Analysis & Insights**

This phase will focus on pharmaceutical product distributions, ingredient patterns, manufacturer analysis, dosage forms, and healthcare data insights.