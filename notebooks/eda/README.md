# Exploratory Data Analysis (EDA)

## 1. Overview

This directory contains the Jupyter notebooks developed for the Exploratory Data Analysis (EDA) phase of the **Pharmaceutical Data Intelligence & Analytics Platform**.

The purpose of this phase is to explore, profile, analyze, and visualize pharmaceutical and healthcare datasets integrated into the PostgreSQL database.

The EDA workflow examines:

- Pharmaceutical product portfolio characteristics
- Active ingredient diversity and distributions
- Dosage forms and routes of administration
- Manufacturer portfolio patterns
- DailyMed drug label relationships
- Product and package structures
- Ingredient strength information
- NPPES healthcare provider records
- Relationships across available datasets

The analysis is organized into one overview notebook and ten focused analytical notebooks. Each notebook follows a documented, reproducible workflow.

## 2. Notebook Architecture

The directory contains eleven Jupyter notebooks.

| Notebook | Analytical Area | Purpose |
|---|---|---|
| `00_eda_overview.ipynb` | EDA Overview | Introduces the EDA methodology, data sources, notebook structure, and execution workflow. |
| `01_product_portfolio.ipynb` | Product Portfolio | Examines the overall pharmaceutical product landscape. |
| `02_active_ingredients.ipynb` | Active Ingredients | Analyzes ingredient diversity, frequency, and product associations. |
| `03_dosage_forms.ipynb` | Dosage Forms | Examines pharmaceutical dosage form distributions. |
| `04_routes.ipynb` | Routes of Administration | Explores available drug administration routes. |
| `05_manufacturers.ipynb` | Manufacturers | Evaluates manufacturer distributions and portfolio characteristics. |
| `06_dailymed_labels.ipynb` | DailyMed Labels | Investigates drug label records and product-label relationships. |
| `07_product_packages.ipynb` | Product Packages | Examines package records and product-package relationships. |
| `08_strength_analysis.ipynb` | Ingredient Strengths | Analyzes extracted ingredient strength values and their availability. |
| `09_nppes_providers.ipynb` | NPPES Providers | Profiles healthcare provider records and taxonomy information. |
| `10_cross_dataset_analysis.ipynb` | Cross-Dataset Analysis | Examines documented relationships and coverage across integrated datasets. |

## 3. Notebook Documentation Standards

Each analytical notebook is structured to communicate both the analytical process and its findings.

The recommended notebook structure is:

1. Executive Summary
2. Analysis Objectives
3. Analytical Questions
4. Data Sources and Schema
5. Methodology
6. Data Extraction
7. Exploratory Data Analysis
8. Data Quality Assessment
9. Data Visualization
10. Key Findings
11. Limitations
12. Conclusion

Individual analytical sections should follow this sequence:

- **Analytical Question:** What are we investigating?
- **Business Relevance:** Why is the question important?
- **Methodology:** How will the analysis be performed?
- **Python Implementation:** Which code and analytical techniques are used?
- **Results:** What do the tables, statistics, and visualizations show?
- **Interpretation:** What can reasonably be concluded from the results?

Not every notebook requires identical analytical methods. The structure should be adapted to the dataset and the questions being investigated.

The overview notebook (`00_eda_overview.ipynb`) provides the shared methodology and navigation. Detailed findings belong in their respective analytical notebooks rather than being repeated in the overview.

## 4. Technology Stack

The EDA phase uses the following technologies:

| Technology | Purpose |
|---|---|
| Python | Analytical programming |
| Jupyter Notebook | Interactive analysis and documentation |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| SQLAlchemy | PostgreSQL connectivity |
| PostgreSQL | Relational data storage and querying |
| Matplotlib | Statistical visualization |
| Seaborn | Statistical graphics |
| Plotly | Interactive visualizations |

## 5. SQL and Python Analysis Architecture

SQL-based analytical queries and Python-based exploratory analysis are maintained separately to avoid unnecessary duplication.

### SQL Analysis

SQL analysis scripts are maintained under:

`database/analysis/`

These scripts perform database-level analytical queries, aggregations, and relationship checks.

### Python Analysis

Jupyter notebooks are maintained under:

`notebooks/eda/`

They use Python and Pandas to perform exploratory analysis, statistical summaries, data profiling, visualizations, and interpretation.

### Reusable Python Modules

Shared Python functionality is maintained under:

`src/analysis/`

This includes:

- `database.py` — Database connection utilities
- `data_loader.py` — Reusable query and data-loading functions
- `cleaning.py` — Data cleaning utilities
- `visualization.py` — Visualization functions

Reusable functions should be maintained in these modules rather than repeatedly implemented across notebooks.

## 6. Database Connectivity and Configuration

The notebooks connect to the PostgreSQL database through the shared SQLAlchemy database utilities.

Database credentials are stored locally in the project's `.env` file.

An example configuration is provided in:

`.env.example`

Security requirements:

- Never hardcode database passwords in notebooks.
- Never commit `.env` files containing credentials.
- Use the shared database connection module.
- Keep environment-specific configuration outside the analytical code.

## 7. Execution Workflow

The recommended execution sequence is:

### Step 1 — EDA Orientation

Run:

`00_eda_overview.ipynb`

Review the project scope, methodology, data sources, analytical questions, and notebook structure.

### Step 2 — Individual Dataset Analysis

Execute the analytical notebooks in numerical order:

1. `01_product_portfolio.ipynb`
2. `02_active_ingredients.ipynb`
3. `03_dosage_forms.ipynb`
4. `04_routes.ipynb`
5. `05_manufacturers.ipynb`
6. `06_dailymed_labels.ipynb`
7. `07_product_packages.ipynb`
8. `08_strength_analysis.ipynb`
9. `09_nppes_providers.ipynb`

Notebook 09 begins with schema inspection. Actual database column names must be verified before selecting NPPES fields.

### Step 3 — Integrated Analysis

Run:

`10_cross_dataset_analysis.ipynb`

This notebook examines documented relationships and coverage across the available datasets.

### Step 4 — Results and Reporting

Review the analytical findings and consolidate validated results into the EDA report.

If the database or source data changes, rerun the relevant notebooks to maintain reproducibility.

## 8. Analytical Principles

All analyses must follow consistent data science and research principles.

- Use actual database values and preserve source identifiers.
- Distinguish observations from interpretations.
- Explicitly report missing and incomplete values.
- Investigate unusual records rather than silently removing them.
- Document data cleaning and normalization decisions.
- Avoid unsupported assumptions about dataset relationships.
- Verify join keys before performing cross-dataset analysis.
- Use appropriate denominators when calculating percentages.
- Clearly communicate analytical limitations.
- Save reproducible tables and visualizations.
- Do not present correlation as causation.

## 9. Important Data Limitations

### 9.1 FDA National Drug Code Data

An NDC listing does not, by itself, establish that a product has FDA approval.

Product information must be interpreted within the scope and limitations of the source dataset.

### 9.2 DailyMed Data

A relationship between a product and a DailyMed label represents a metadata linkage.

It does not automatically establish that every ingredient, strength, or other label detail has been extracted and independently verified.

### 9.3 NPPES Data

An NPI record does not independently establish current professional licensure or active pharmacy operation.

NPPES provider records must be analyzed as a separate dataset unless a valid and documented relationship is established.

### 9.4 Ingredient Data

Ingredient counts and extracted strength values must be interpreted within the context of the source data and its structure.

The `products.strength` field is not populated in the current database snapshot. Ingredient strength analysis should therefore use the available `drug_ingredients.strength` field.

Missing ingredient information must not be synthetically populated.

### 9.5 Product and Package Relationships

Product and package records represent different levels of the product data structure.

Package-level observations should not be interpreted as equivalent to distinct pharmaceutical product counts.

## 10. Output Management

All generated EDA outputs are stored in the reporting directory.

### Figures

`reports/eda/figures/`

Contains static and interactive analytical visualizations.

### Tables

`reports/eda/tables/`

Contains exported descriptive statistics, analytical summaries, and supporting tables.

### Consolidated Report

`reports/eda/EDA_Report.md`

Contains the consolidated EDA findings, interpretations, data quality observations, limitations, and conclusions.

Notebook outputs should support the final report and remain traceable to the relevant analytical notebook.

## 11. EDA Deliverables

The EDA phase is expected to produce:

- Descriptive statistical summaries
- Product portfolio profiling
- Active ingredient diversity analysis
- Dosage form and administration route distributions
- Manufacturer portfolio analysis
- DailyMed label coverage analysis
- Product-package relationship analysis
- Ingredient strength availability and distribution analysis
- NPPES provider and taxonomy profiling
- Cross-dataset relationship analysis
- Data quality observations
- Reproducible visualizations
- Exportable analytical tables
- Documented findings and limitations
- A consolidated EDA report

## 12. Completion Criteria

The EDA phase is considered complete when:

1. All ten analytical notebooks have been executed successfully.
2. Analytical questions are addressed using validated database results.
3. Relevant data quality issues are documented.
4. Visualizations and analytical tables are generated.
5. Findings are interpreted without unsupported assumptions.
6. Important source and methodological limitations are documented.
7. The consolidated EDA report is completed.
8. The notebooks can be rerun using the documented environment and database configuration.

---

**Project:** Pharmaceutical Data Intelligence & Analytics Platform
**Phase:** Exploratory Data Analysis (EDA)
**Environment:** Python, Jupyter Notebook, PostgreSQL
**Notebook Count:** 11 (1 overview + 10 analytical notebooks)