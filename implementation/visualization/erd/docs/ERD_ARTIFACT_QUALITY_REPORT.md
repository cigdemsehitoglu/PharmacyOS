# PharmacyOS — ERD Artifact Quality Report

- Generated at: 2026-12-18T13:17:56.113203+00:00
- Overall status: **PASS**
- Checks passed: 28
- Checks failed: 0
- Manifest records: 27

## Database Schema Baseline

| Metric | Verified Value |
|---|---:|
| PostgreSQL tables | 21 |
| Columns | 223 |
| Primary key constraints | 21 |
| Primary key columns | 22 |
| Foreign key constraints | 20 |
| Composite primary keys | 1 |

## Validation Results

| Check | Status | Details |
|---|---|---|
| CSV: table_inventory.csv | PASS | Expected rows=21; Actual rows=21 |
| CSV: column_inventory.csv | PASS | Expected rows=223; Actual rows=223 |
| CSV: primary_key_inventory.csv | PASS | Expected rows=22; Actual rows=22 |
| CSV: foreign_key_relationships.csv | PASS | Expected rows=20; Actual rows=20 |
| CSV: external_foreign_key_relationships.csv | PASS | Expected rows=5; Actual rows=5 |
| Domain table assignment | PASS | Domains=5; Assigned tables=21; Database tables=21 |
| DIAGRAM: overview/pharmacyos_erd_overview.png | PASS | Valid PNG; dimensions=5478x3278 |
| DIAGRAM: overview/pharmacyos_erd_overview.svg | PASS | Valid SVG XML; root={http://www.w3.org/2000/svg}svg |
| DIAGRAM: domains/pharmacyos_erd_product_dailymed.png | PASS | Valid PNG; dimensions=4446x2515 |
| DIAGRAM: domains/pharmacyos_erd_product_dailymed.svg | PASS | Valid SVG XML; root={http://www.w3.org/2000/svg}svg |
| DIAGRAM: domains/pharmacyos_erd_rxnorm.png | PASS | Valid PNG; dimensions=4446x4607 |
| DIAGRAM: domains/pharmacyos_erd_rxnorm.svg | PASS | Valid SVG XML; root={http://www.w3.org/2000/svg}svg |
| DIAGRAM: domains/pharmacyos_erd_rxclass.png | PASS | Valid PNG; dimensions=4446x1552 |
| DIAGRAM: domains/pharmacyos_erd_rxclass.svg | PASS | Valid SVG XML; root={http://www.w3.org/2000/svg}svg |
| DIAGRAM: domains/pharmacyos_erd_nppes.png | PASS | Valid PNG; dimensions=2926x1911 |
| DIAGRAM: domains/pharmacyos_erd_nppes.svg | PASS | Valid SVG XML; root={http://www.w3.org/2000/svg}svg |
| DIAGRAM: domains/pharmacyos_erd_pharmacy_operations.png | PASS | Valid PNG; dimensions=4446x2156 |
| DIAGRAM: domains/pharmacyos_erd_pharmacy_operations.svg | PASS | Valid SVG XML; root={http://www.w3.org/2000/svg}svg |
| DOCUMENTATION: README.md | PASS | Size=3911 bytes |
| DOCUMENTATION: docs\DATA_MODEL_NOTES.md | PASS | Size=1364 bytes |
| DOCUMENTATION: diagrams\domains\README.md | PASS | Size=513 bytes |
| DOCUMENTATION: docs\domains\DOMAIN_DIAGRAM_CATALOG.md | PASS | Size=1560 bytes |
| DOCUMENTATION: docs\domains\product_dailymed.md | PASS | Size=836 bytes |
| DOCUMENTATION: docs\domains\rxnorm.md | PASS | Size=979 bytes |
| DOCUMENTATION: docs\domains\rxclass.md | PASS | Size=789 bytes |
| DOCUMENTATION: docs\domains\nppes.md | PASS | Size=764 bytes |
| DOCUMENTATION: docs\domains\pharmacy_operations.md | PASS | Size=966 bytes |
| Visualization README | PASS | e:\Projects\pharmacy-management-system\implementation\visualization\README.md |

## Artifact Integrity

SHA-256 checksums are recorded in:
`data/ERD_ARTIFACT_MANIFEST.csv`

The manifest records relative paths, artifact types, file sizes,
and SHA-256 hashes. It does not contain database credentials.

## Scope

This validation checks exported metadata, diagram file integrity,
domain table coverage, and documentation presence.
It does not replace a manual visual readability review.
