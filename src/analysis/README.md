
# Python Analysis Module

## 1. Overview

The `src/analysis/` directory contains reusable Python modules responsible for supporting the Exploratory Data Analysis (EDA) phase of the Pharmaceutical Data Intelligence & Analytics Platform.

The purpose of this module is to provide a structured, reusable, and maintainable Python analysis layer for working with pharmaceutical and healthcare datasets stored in the PostgreSQL database.

The analysis modules are designed to support:

- Database connectivity.
- Data extraction and loading.
- Data cleaning and preprocessing.
- Exploratory data analysis.
- Statistical summaries.
- Data visualization.
- Reproducible analytical workflows.

## 2. Architecture

The Python analysis layer follows a modular structure.

```text
src/
└── analysis/
    ├── __init__.py
    ├── database.py
    ├── data_loader.py
    ├── cleaning.py
    ├── visualization.py
    └── README.md
```

Each module has a separate responsibility to improve code organization, maintainability, and reusability.

## 3. Module Responsibilities

### 3.1 database.py

**Purpose:** Database connectivity and connection management.

Responsibilities:

- Establish connections to PostgreSQL.
- Read database configuration from environment variables.
- Provide reusable database connection functionality.
- Support SQL query execution and data retrieval.
- Handle database connection errors.

Database:
`pharmacyos`

Database credentials must be stored in environment variables and must never be hardcoded in source files.

### 3.2 data_loader.py

**Purpose:** Data extraction and loading.

Responsibilities:

- Retrieve data from PostgreSQL tables.
- Execute analytical SQL queries.
- Load query results into Pandas DataFrames.
- Support reusable data extraction functions.
- Retrieve data from multiple tables when required.
- Preserve the original source data during extraction.

Primary datasets:

- products
- drug_ingredients
- product_packages
- dailymed_labels
- dailymed_label_products
- nppes_providers
- nppes_provider_taxonomies

### 3.3 cleaning.py

**Purpose:** Data cleaning and preprocessing.

Responsibilities:

- Identify missing values.
- Examine duplicate records.
- Standardize text fields where appropriate.
- Normalize categorical values when justified.
- Identify inconsistent naming patterns.
- Prepare analytical datasets.
- Document data transformation decisions.

Important principles:

- Original database records must not be modified by EDA cleaning operations.
- Missing pharmaceutical information must not be fabricated.
- Ingredient relationships must not be inferred without evidence.
- Cleaning decisions must be documented and reproducible.
- Raw and cleaned analytical data should remain distinguishable.

### 3.4 visualization.py

**Purpose:** Reusable data visualization functions.

Responsibilities:

- Generate frequency distribution charts.
- Create categorical comparison charts.
- Visualize missing-value distributions.
- Create ingredient and product distribution charts.
- Visualize dosage form and administration route distributions.
- Generate manufacturer and package analysis charts.
- Save figures in the designated report directory.

Visualization output:

`reports/eda/figures/`

Recommended libraries:

- Matplotlib
- Seaborn
- Plotly

Charts should include meaningful titles, axis labels, legends where necessary, and readable formatting.

## 4. Data Sources

The Python analysis layer works with datasets imported into the PostgreSQL database.

| Dataset | Main Table | Analytical Purpose |
|---|---|---|
| FDA NDC | products | Product portfolio analysis |
| FDA NDC | drug_ingredients | Active ingredient analysis |
| FDA NDC | product_packages | Package analysis |
| DailyMed | dailymed_labels | Drug label analysis |
| DailyMed | dailymed_label_products | Label-product relationships |
| NPPES | nppes_providers | Healthcare provider analysis |
| NPPES | nppes_provider_taxonomies | Provider taxonomy analysis |

## 5. Analytical Workflow

The expected analytical workflow is:

1. Establish a database connection.
2. Extract the required dataset.
3. Load the extracted records into Pandas DataFrames.
4. Inspect the dataset structure.
5. Evaluate missing values and duplicates.
6. Apply documented preprocessing when necessary.
7. Perform exploratory and statistical analysis.
8. Generate visualizations.
9. Export analytical tables and figures.
10. Document findings in the EDA report.

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PostgreSQL | Relational database |
| SQLAlchemy | Database connectivity |
| Psycopg | PostgreSQL driver |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive visualization |
| Jupyter Notebook | Interactive analysis |

## 7. Output Structure

Analytical outputs should be stored separately from source code.

```text
reports/
└── eda/
    ├── figures/
    ├── tables/
    └── EDA_Report.md
```

### Figures

Generated charts and visualizations.

### Tables

Exported analytical summaries, frequency tables, and statistical results.

### EDA_Report.md

Consolidated documentation of analytical methods, findings, interpretations, and limitations.

## 8. Data Integrity and Analytical Principles

The Python analysis layer must follow the data integrity principles established during Phase 2.

- Do not infer FDA approval from NDC listing.
- Do not assume NPPES registration proves current licensure or active pharmacy operation.
- Do not create unsupported relationships between datasets.
- Do not synthesize missing ingredient information.
- Use validated primary and foreign key relationships.
- Distinguish missing values from actual zero values.
- Preserve source data and document transformations.
- Avoid making clinical or commercial claims unsupported by the available data.

## 9. Reproducibility and Maintainability

All analytical functions should be designed for reuse.

Development principles:

- Use descriptive function and variable names.
- Avoid unnecessary code duplication.
- Keep database access separate from data processing.
- Keep cleaning operations separate from visualization.
- Use consistent output paths.
- Document function inputs and outputs.
- Handle exceptions appropriately.
- Avoid hardcoded credentials and machine-specific paths.

## 10. Integration with Other Project Components

The Python analysis layer works alongside:

| Component | Responsibility |
|---|---|
| `database/analysis/` | SQL-based analytical queries |
| `notebooks/eda/` | Interactive exploratory analysis |
| `src/analysis/` | Reusable Python functionality |
| `reports/eda/` | Analytical outputs and final report |
| `database/validation/` | Database integrity and quality checks |

SQL scripts provide reusable database-level analysis, while Python modules support extraction, preprocessing, statistical analysis, and visualization.

Jupyter notebooks combine these capabilities into documented analytical workflows.

## 11. Current Development Status

**Phase:** Phase 3 — Exploratory Data Analysis

**Status:** In Progress

The Python analysis module structure has been established.

Implementation and verification of individual functions will be documented as the EDA workflow progresses.

---

**Project:** Pharmaceutical Data Intelligence & Analytics Platform
**Module:** Python Analysis Layer
**Database:** PostgreSQL — pharmacyos
