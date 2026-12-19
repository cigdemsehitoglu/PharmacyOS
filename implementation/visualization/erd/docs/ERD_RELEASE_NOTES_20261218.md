# PharmacyOS ERD Release Notes

## Release Information

- Release date: 20261218
- Database: `pharmacyos`
- Schema: `public`
- Validation status: PASS

## Verified Schema

| Metric | Value |
|---|---:|
| Tables | 21 |
| Columns | 223 |
| Primary key constraints | 21 |
| Primary key columns | 22 |
| Foreign key constraints | 20 |
| Internal domain relationships | 15 |
| Cross-domain relationships | 5 |
| Domain diagrams | 5 |
| PNG and SVG diagram files | 12 |

## Included Deliverables

- PostgreSQL schema overview diagram.
- Five domain-level ERD diagrams.
- PNG and SVG diagram formats.
- Table and column inventories.
- Primary key inventory.
- Foreign key relationship inventory.
- Cross-domain relationship inventory.
- Data model documentation.
- Domain diagram catalog.
- Artifact quality report.
- SHA-256 artifact manifest.

## Scope

The package documents the physical PostgreSQL schema.
Only declared database foreign keys are represented as
enforced relationships.

The operational tables are retained regardless of their
current record counts.

## Reproducibility

The source notebook is maintained separately under:

`research/pharmaceutical_data_modeling/01_pharmaceutical_data_modeling_schema_inventory.ipynb`
