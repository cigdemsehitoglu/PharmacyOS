# PharmacyOS — Data Model Notes

## Primary Key Design

The public schema contains 21 primary key constraints
covering 22 primary key columns.

The `rxclass_classes` table uses a composite primary key:

- `class_type`
- `class_id`

Both columns jointly identify a row.

## Foreign Key Design

The public schema contains 20 declared foreign key constraints.

Each relationship is documented in:

`../data/foreign_key_relationships.csv`

The referencing table and column identify the child side.
The referenced table and column identify the parent side.

## Domain Classification

The current schema can be explored through these subject areas:

1. Product and DailyMed data
2. RxNorm terminology and crosswalks
3. RxClass classifications
4. NPPES provider directory
5. Pharmacy operations

These categories are organizational groupings.
They do not create additional database constraints.

## Interpretation Rules

- PK: Primary key.
- FK: Foreign key.
- A composite PK requires all listed columns.
- A declared FK represents a database-enforced relationship.
- A logical association without an FK must be identified separately.
- An empty operational table is still a valid schema entity.

## Data Integrity

The exported metadata is derived from PostgreSQL
`information_schema` through a read-only connection.
