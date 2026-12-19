# PharmacyOS — ERD Delivery Index

Last updated: 2026-12-18

## Project Scope

This package documents the physical PostgreSQL schema of the PharmacyOS Pharmaceutical Data Engineering & Intelligence Platform.

The database schema is extracted through a read-only connection. Database-declared constraints are distinguished from logical associations.

## Verified Database Baseline

| Metric | Value |
|---|---:|
| Database | `pharmacyos` |
| Schema | `public` |
| Tables | 21 |
| Views | 0 |
| Columns | 223 |
| Primary key constraints | 21 |
| Primary key columns | 22 |
| Foreign key constraints | 20 |
| Foreign key columns | 20 |
| Cross-domain FK references | 5 |

## Domain Coverage

| Domain | Tables | Columns | Internal FKs | External References |
|---|---:|---:|---:|---:|
| Product & DailyMed | 5 | 41 | 4 | 0 |
| RxNorm | 6 | 89 | 5 | 2 |
| RxClass | 3 | 25 | 0 | 0 |
| NPPES | 2 | 27 | 1 | 0 |
| Pharmacy Operations | 5 | 41 | 5 | 3 |

## Diagram Catalog

| Diagram | PNG | SVG | Documentation |
|---|---|---|---|
| Overall schema | [pharmacyos_erd_overview.png](../diagrams/overview/pharmacyos_erd_overview.png) | [pharmacyos_erd_overview.svg](../diagrams/overview/pharmacyos_erd_overview.svg) | Main README |
| Product & DailyMed | [pharmacyos_erd_product_dailymed.png](../diagrams/domains/pharmacyos_erd_product_dailymed.png) | [pharmacyos_erd_product_dailymed.svg](../diagrams/domains/pharmacyos_erd_product_dailymed.svg) | `product_dailymed.md` |
| RxNorm | [pharmacyos_erd_rxnorm.png](../diagrams/domains/pharmacyos_erd_rxnorm.png) | [pharmacyos_erd_rxnorm.svg](../diagrams/domains/pharmacyos_erd_rxnorm.svg) | `rxnorm.md` |
| RxClass | [pharmacyos_erd_rxclass.png](../diagrams/domains/pharmacyos_erd_rxclass.png) | [pharmacyos_erd_rxclass.svg](../diagrams/domains/pharmacyos_erd_rxclass.svg) | `rxclass.md` |
| NPPES | [pharmacyos_erd_nppes.png](../diagrams/domains/pharmacyos_erd_nppes.png) | [pharmacyos_erd_nppes.svg](../diagrams/domains/pharmacyos_erd_nppes.svg) | `nppes.md` |
| Pharmacy Operations | [pharmacyos_erd_pharmacy_operations.png](../diagrams/domains/pharmacyos_erd_pharmacy_operations.png) | [pharmacyos_erd_pharmacy_operations.svg](../diagrams/domains/pharmacyos_erd_pharmacy_operations.svg) | `pharmacy_operations.md` |

## Schema Data Exports

| File | Purpose |
|---|---|
| `table_inventory.csv` | PostgreSQL table inventory |
| `column_inventory.csv` | Column definitions, data types, and key flags |
| `primary_key_inventory.csv` | Primary key definitions and column order |
| `foreign_key_relationships.csv` | Declared foreign key relationships |
| `external_foreign_key_relationships.csv` | Cross-domain foreign key references |
| `ERD_ARTIFACT_MANIFEST.csv` | File sizes and SHA-256 checksums |

## Documentation

- `README.md`: Main ERD project guide.
- `docs/DATA_MODEL_NOTES.md`: Data modeling rules and interpretation.
- `docs/domains/DOMAIN_DIAGRAM_CATALOG.md`: Domain diagram catalog.
- `docs/ERD_ARTIFACT_QUALITY_REPORT.md`: File and metadata validation report.
- `docs/domains/`: Domain-specific data model notes.
- `docs/ERD_RELEASE_NOTES_*.md`: Version-specific release notes.

## Reproducibility

Source notebook:

`research/pharmaceutical_data_modeling/01_pharmaceutical_data_modeling_schema_inventory.ipynb`

The notebook queries PostgreSQL metadata using a read-only connection and generates the schema inventories and ERD artifacts.

## Versioned Releases

Release ZIP files, metadata, checksums, and release history are maintained in `releases/`.

See `releases/RELEASE_CATALOG.csv` for the release history.

## Important Modeling Rules

- A declared PostgreSQL foreign key is represented as an enforced relationship.
- Relationships without database constraints must not be presented as physical foreign keys.
- Composite primary keys must retain all participating columns.
- Empty operational tables remain part of the physical database schema.
- PNG files are intended for presentation; SVG files provide scalable diagrams.

## Scope Limitations

The diagrams document the physical schema and declared constraints. They do not claim that every logical business association is enforced by the database. Visual readability still requires human review.


## HTML ERD Gallery

The complete ERD collection is available through a local static HTML gallery:

`../gallery/index.html`

Gallery documentation:

`../gallery/README.md`

The gallery includes:
- Complete PostgreSQL schema overview.
- Five domain-level ERD diagrams.
- PNG previews and SVG links.
- Table, column, and relationship metrics.

All gallery assets are stored locally within this ERD directory.

## Visualization Asset Organization

The ERD module is maintained independently under `erd/`.

Reusable reporting and data quality assets are maintained separately under:

`implementation/visualization/shared_assets/pharmacyos/`

The local HTML ERD gallery is maintained under `gallery/`.
The ERD module has no dependency on an external dashboard platform.
