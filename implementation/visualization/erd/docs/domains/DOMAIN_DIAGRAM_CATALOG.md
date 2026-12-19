# PharmacyOS — Domain ERD Catalog

All diagrams are derived from the PostgreSQL public schema.

| Domain | Tables | Columns | Internal FKs | External References |
|---|---:|---:|---:|---:|
| PRODUCT & DAILYMED | 5 | 41 | 4 | 0 |
| RXNORM TERMINOLOGY | 6 | 89 | 5 | 2 |
| RXCLASS CLASSIFICATION | 3 | 25 | 0 | 0 |
| NPPES PROVIDER DIRECTORY | 2 | 27 | 1 | 0 |
| PHARMACY OPERATIONS | 5 | 41 | 5 | 3 |

## Diagram Files

### PRODUCT & DAILYMED

- PNG: `../../diagrams/domains/pharmacyos_erd_product_dailymed.png`
- SVG: `../../diagrams/domains/pharmacyos_erd_product_dailymed.svg`
- Documentation: `product_dailymed.md`

### RXNORM TERMINOLOGY

- PNG: `../../diagrams/domains/pharmacyos_erd_rxnorm.png`
- SVG: `../../diagrams/domains/pharmacyos_erd_rxnorm.svg`
- Documentation: `rxnorm.md`

### RXCLASS CLASSIFICATION

- PNG: `../../diagrams/domains/pharmacyos_erd_rxclass.png`
- SVG: `../../diagrams/domains/pharmacyos_erd_rxclass.svg`
- Documentation: `rxclass.md`

### NPPES PROVIDER DIRECTORY

- PNG: `../../diagrams/domains/pharmacyos_erd_nppes.png`
- SVG: `../../diagrams/domains/pharmacyos_erd_nppes.svg`
- Documentation: `nppes.md`

### PHARMACY OPERATIONS

- PNG: `../../diagrams/domains/pharmacyos_erd_pharmacy_operations.png`
- SVG: `../../diagrams/domains/pharmacyos_erd_pharmacy_operations.svg`
- Documentation: `pharmacy_operations.md`

## Cross-Domain Relationships

See `../../data/external_foreign_key_relationships.csv` for the complete list of declared foreign keys crossing domain boundaries.
