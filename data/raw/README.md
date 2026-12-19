PharmacyOS — Data Sources, Inventory & Governance
Project: PharmacyOS — Starter Edition
Documentation scope: External reference datasets used by the prototype
Registry convention: File-level inventory; unknown values are explicitly left unverified rather than estimated.
1. Project data-source overview
PharmacyOS uses public U.S. pharmaceutical and healthcare reference datasets for its drug catalogue and pharmacy-organization reference layer. Operational pharmacy activity (suppliers, stock receipts, sales and inventory movements) is demonstration data and must be synthetic.
Source	Dataset	Role in PharmacyOS	Acquisition / inventory status
U.S. Food and Drug Administration (FDA)	National Drug Code (NDC) Directory	Core drug-product catalogue: product identifiers and available product attributes	Target archive identified; local file presence and integrity still need confirmation
National Library of Medicine (NLM)	DailyMed Structured Product Labeling (SPL), Human Prescription Drug full release	Drug-label enrichment: ingredients, indications, warnings, dosage and other structured label sections	Six archive parts reported as available locally; file-level validation pending
Centers for Medicare & Medicaid Services (CMS)	National Plan and Provider Enumeration System (NPPES)	Identify and map healthcare providers and pharmacy organizations using NPI and taxonomy information	Not acquired for this project yet; defer until the FDA and DailyMed pipeline is working


2. Source specifications
2.1 FDA — National Drug Code Directory
- Provider: U.S. Food and Drug Administration (FDA)
- Dataset: National Drug Code (NDC) Directory
- Official API documentation: https://open.fda.gov/apis/drug/ndc/
- Bulk download directory: https://download.open.fda.gov/drug/ndc/
- Target archive filename: drug-ndc-0001-of-0001.json.zip
- Expected format: ZIP archive containing JSON data
- Primary identifier: NDC
- PharmacyOS role: Supply the baseline drug-product catalogue and available attributes such as product name, labeler, dosage form, strength and package information.
- Raw destination: data/raw/fda/
- Processed destination: data/processed/fda/
- Current project note: The target filename and official download location have been identified. The archive's presence, actual byte size, SHA-256 checksum and ZIP integrity must be checked on the project machine before the source is marked verified.
Regulatory interpretation: An entry in the NDC Directory is not, by itself, evidence that FDA has approved the product. NDC listing must not be described as FDA approval.
2.2 NLM DailyMed — Structured Product Labeling
- Provider: U.S. National Library of Medicine (NLM)
- Dataset: DailyMed Structured Product Labeling (SPL), Human Prescription Drug full release
- Official DailyMed website: https://dailymed.nlm.nih.gov/dailymed/
- SPL resources / downloads: https://dailymed.nlm.nih.gov/dailymed/spl-resources.cfm
- Expected format: ZIP archives containing structured XML and related SPL files
- Primary identifier: SPL Set ID
- PharmacyOS role: Enrich product records with label content, including ingredients, indications, warnings, dosage information and other available sections.
- Raw destination: data/raw/dailymed/
- Processed destination: data/processed/dailymed/
- Acquisition note: Six parts of the Human Prescription Drug full-release archive have been reported by the project owner. The six filenames and reported sizes are listed in source_registry.csv.
- Release-date note: The archive parts were reported as last modified on 11 December 2026. This is not treated as a verified provider release date or confirmed download timestamp; those values must be checked against archive metadata or the provider's release information.
Data interpretation: DailyMed provides drug labeling information. A label record does not independently establish FDA approval, current market availability, or clinical suitability for an individual patient.
2.3 CMS — NPPES NPI Registry
- Provider: Centers for Medicare & Medicaid Services (CMS)
- Dataset: National Plan and Provider Enumeration System (NPPES)
- Official NPPES information: https://www.cms.gov/medicare/regulations-guidance/administrative-simplification/data-dissemination
- NPI file download page: https://download.cms.gov/nppes/NPI_Files.html
- Expected format: CSV files distributed in ZIP archives
- Primary identifier: National Provider Identifier (NPI)
- PharmacyOS role: Identify pharmacy organizations and relevant healthcare provider records. Pharmacy records will be selected using provider taxonomy and organization attributes, then checked before integration.
- Raw destination: data/raw/nppes/
- Processed destination: data/processed/nppes/
- Current project status: No NPPES archive has been confirmed as downloaded for this project. Do not download the complete national archive until the required pharmacy subset and processing approach are defined.
Data interpretation: NPI registration alone does not establish that an organization is currently operating or holds an active pharmacy licence in a particular state.
3. Local data layout
data/
├── README.md
├── source_registry.csv
├── raw/
│   ├── fda/
│   ├── dailymed/
│   └── nppes/
├── processed/
│   ├── fda/
│   ├── dailymed/
│   └── nppes/
├── staging/
└── sample/
raw/ preserves original source downloads. staging/ is for intermediate extracts. processed/ contains normalized, validated outputs. sample/ contains small, non-sensitive examples used for tests or demonstrations.
4. File inventory and verification policy
The companion source_registry.csv is the file-level inventory. It records the known filenames and source attribution, reported DailyMed sizes, and the verification fields required for reproducibility.

The following rules apply:
1. Do not invent file sizes, download timestamps, record counts, release identifiers or checksums.
2. A reported file size is not a verified filesystem size. Confirm it on the machine where the archive is stored.
3. A filesystem creation or modification timestamp is not necessarily the original download timestamp.
4. Calculate SHA-256 from the actual local file. Recalculate it after any replacement and update the registry.
5. Opening a ZIP and listing its entries is an initial check only. A complete integrity check should test the archive entries/CRC, and extraction should be performed to a controlled destination.
6. Keep source archives unchanged. Perform extraction and transformation into separate directories.
7. Record the provider's release identifier/date from provider metadata when available; do not infer it from the date a file was moved or copied.
5. Data pipeline
Official source → raw archive → archive/file validation → staging extraction → normalization → quality checks → PostgreSQL → SQL analytics → Streamlit dashboard
Source-specific integration
- FDA NDC: establish the product catalogue and preserve NDC as a source identifier.
- DailyMed SPL: parse XML and connect label records to product records only through validated identifiers or documented crosswalks. Do not rely on name similarity alone.
- CMS NPPES: filter relevant pharmacy/provider records using taxonomy and organization fields; preserve NPI and source metadata.
6. Data quality and governance
- Preserve provenance: provider, dataset, source URL, release/version, acquisition date and file checksum.
- Separate source data from derived data.
- Validate required fields, data types, identifier formats, duplicate keys and referential integrity.
- Keep a record of rejected, unmatched and incomplete records; do not silently discard them.
- Document transformations and parsing assumptions in the ETL code and project documentation.
- Keep large raw archives out of Git. Commit documentation and reproducible code, not bulk source archives.
- Never commit database passwords, API keys or .env files.
- Use synthetic data for suppliers, purchases, stock lots, sales and inventory movements.
- Do not use real patient records or confidential prescription information in this Starter Edition.
7. Scope and limitations
PharmacyOS Starter Edition is a portfolio and analytics prototype. It is not a production dispensing system, prescribing platform, insurance/PBM claims processor, controlled-substance workflow, or patient-management system. Public datasets can be incomplete, duplicated, delayed or outdated. Dashboard results must be interpreted with source dates and limitations in mind.
Companion inventory: data/source_registry.csv
Documentation rule: Update the registry from actual local files and provider metadata; never mark a source fully validated solely because its filename is known.