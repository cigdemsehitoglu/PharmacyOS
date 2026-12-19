# PharmacyOS — Entity Relationship Diagrams

## Purpose

This directory contains the PostgreSQL schema documentation,
entity relationship diagrams (ERDs), and exported schema metadata
for the PharmacyOS Pharmaceutical Data Engineering & Intelligence Platform.

The diagrams are generated from the actual PostgreSQL database,
not from manually assumed relationships.

## Database Scope

| Metric | Verified Value |
|---|---:|
| Database | pharmacyos |
| Schema | public |
| Tables | 21 |
| Views | 0 |
| Columns | 223 |
| Primary key constraints | 21 |
| Primary key columns | 22 |
| Foreign key constraints | 20 |
| Foreign key columns | 20 |
| Composite primary keys | 1 |

**Composite primary key:** `rxclass_classes (class_type, class_id)`

## Directory Structure

```text
erd/
├── README.md
├── diagrams/
│   ├── overview/
│   │   ├── pharmacyos_erd_overview.png
│   │   └── pharmacyos_erd_overview.svg
│   └── domains/
├── data/
│   ├── table_inventory.csv
│   ├── column_inventory.csv
│   ├── primary_key_inventory.csv
│   └── foreign_key_relationships.csv
└── docs/
    └── DATA_MODEL_NOTES.md
```

## Diagram Catalog

### PostgreSQL Schema Overview

- PNG: `diagrams/overview/pharmacyos_erd_overview.png`
- SVG: `diagrams/overview/pharmacyos_erd_overview.svg`

The overview contains all 21 tables and the 20 declared
foreign key relationships.

Domain-specific diagrams will be maintained separately under
`diagrams/domains/`.

## Schema Metadata

The `data/` directory contains database-derived CSV exports:

| File | Description |
|---|---|
| `table_inventory.csv` | Table names, object types, and column counts |
| `column_inventory.csv` | Column names, data types, nullability, defaults, and key flags |
| `primary_key_inventory.csv` | Primary key definitions and column order |
| `foreign_key_relationships.csv` | Referencing and referenced tables and columns |

## Source of Truth

The PostgreSQL database `pharmacyos`, schema `public`, is the
source of truth for physical table definitions and declared constraints.

Only database-declared foreign keys are represented as enforced
relationships. Additional logical associations must be documented
separately and must not be presented as physical foreign keys.

Operational tables remain part of the schema even when their
current row counts are zero.

## Reproduction

The schema extraction and ERD generation notebook is maintained at:

`research/pharmaceutical_data_modeling/01_pharmaceutical_data_modeling_schema_inventory.ipynb`

The notebook uses a read-only PostgreSQL connection to extract
table, column, primary key, and foreign key metadata.

The database password must remain in the local `.env` file and
must never be committed to source control.

## Snapshot Information

- Generated at: 2026-12-18T16:14:25+03:00
- Database: `pharmacyos`
- Schema: `public`
- Extraction mode: Read-only
- Diagram renderer: Matplotlib

## Limitations

- The overview is a structural summary, not a complete column-level diagram.
- Domain-specific diagrams are maintained as separate deliverables.
- Logical relationships without PostgreSQL foreign key constraints
  are not represented as enforced database relationships.
- CSV exports represent the database state at the extraction time.


## Domain-Level Diagrams

Five detailed domain ERDs are maintained under `diagrams/domains/`.

See `docs/domains/DOMAIN_DIAGRAM_CATALOG.md` for their catalog.

Cross-domain foreign key references are exported to:

`data/external_foreign_key_relationships.csv`

## Column-Level Domain Diagrams

Each domain-level diagram includes all columns and their PostgreSQL
data types, with PK/FK markers and declared internal foreign key links.

## Release Archives

Versioned ERD packages, SHA-256 checksums, and release metadata
are maintained in `releases/`.

See `releases/RELEASE_CATALOG.csv` for the release history.
The active working files remain in the parent ERD directory.

## HTML ERD Gallery

A local visual gallery is available at:

`gallery/index.html`

Open this file in a browser to view the complete schema overview
and all five domain-level ERDs in one place.

## Latest Verified Release

- Archive: `releases/pharmacyos_erd_release_20261218_132829_935900.zip`
- Documentation cleanup: PASS
- Gallery validation: PASS
- Schema inventory validation: PASS
- Shared reporting assets preserved: 9
