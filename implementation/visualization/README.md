# PharmacyOS Visualization Deliverables

Final outputs include PostgreSQL schema/ERD visualizations, HTML dashboard, Excel scorecard, charts, and Power BI reports. Visualizations must distinguish verified data from sampled, inferred, missing, or review-required evidence.

<!-- PHARMACYOS VISUALIZATION CATALOG START -->

## Visualization Asset Catalog

PharmacyOS visualization deliverables are organized into independent modules.

### 1. Entity Relationship Diagrams

**Purpose:** PostgreSQL physical schema documentation.

- ERD project guide: `erd/README.md`
- Interactive-style local gallery: `erd/gallery/index.html`
- Complete delivery index: `erd/docs/ERD_DELIVERY_INDEX.md`
- Version history: `erd/releases/RELEASE_CATALOG.csv`
- Schema inventories: `erd/data/`
- Diagram formats: PNG and SVG

Verified schema scope: 21 tables, 223 columns, 21 primary key constraints,
and 20 foreign key constraints.

### 2. HTML Dashboard

**Purpose:** Portable dashboard preview.

- Dashboard: `html_dashboard/pharmacyos_dashboard_preview.html`

### 3. Shared Pharmaceutical Data Assets

**Purpose:** Reusable reporting and data quality evidence.

- Directory: `shared_assets/pharmacyos/`
- Data dictionary: `data_dictionary.csv`
- Executive KPIs: `executive_kpis.csv`
- Data quality evidence: `data_quality_evidence.csv`
- Data quality findings: `data_quality_findings.csv`
- Data quality summary: `data_quality_summary.csv`
- Source inventory: `source_inventory.csv`
- Table row counts: `table_row_counts.csv`

### Project Organization Rules

- ERD files are maintained independently from dashboard assets.
- PostgreSQL schema metadata is the source of truth for physical ERD relationships.
- Shared reporting assets remain reusable across visualization workflows.
- Versioned ERD release archives are retained under `erd/releases/`.

<!-- PHARMACYOS VISUALIZATION CATALOG END -->
