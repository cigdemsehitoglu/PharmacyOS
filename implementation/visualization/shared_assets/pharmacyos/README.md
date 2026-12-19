# PharmacyOS — Business Intelligence Visualization

This directory contains reusable PharmacyOS reporting, data quality, and source inventory assets.

## Included assets

- `pharmacyos_dashboard_preview.html` — standalone, interactive browser preview.
- `README_DATA_STUDIO.md` — CSV upload and report-building instructions.
- `DASHBOARD_SPECIFICATION.md` — recommended report pages and chart configuration.
- `executive_kpis.csv` — executive scorecard metrics.
- `source_inventory.csv` — five integrated source systems and scope notes.
- `table_row_counts.csv` — 21 PostgreSQL table row counts.
- `data_quality_summary.csv` — framework-level ADQ, Soda and GX results.
- `data_quality_evidence.csv` — selected contract/checkpoint evidence.
- `data_quality_findings.csv` — reconciliation findings and review items.
- `data_dictionary.csv` — field definitions for each dataset.
- `export_manifest.json` — snapshot dates, scope notes and dataset inventory.

## Evidence and freshness

The database baseline is dated **2026-12-16**. Quality evidence is dated **2026-12-17**. These are captured project results, not live queries. The pack was assembled on 2026-12-18.

ADQ: `PASS_WITH_LIMITATIONS` (12 PASS, 3 REVIEW, 0 FAIL). Soda: 7/7 PASS. Great Expectations Source: 10 PASS, 1 REVIEW, 0 FAIL, with 5/5 source checkpoints passing. Great Expectations PostgreSQL Batch: 3/3 PASS.

## Important scope limitations

- No live PostgreSQL connection or automatic refresh is configured.
- Operational tables (`suppliers`, `sales`, `sale_items`, `stock_lots`, `inventory_movements`) are empty in the captured baseline.
- RxClass validation used a stratified sample of five RxCUIs. It is not complete 13,362-RxCUI coverage.
- This project is a pharmaceutical data engineering and intelligence platform, not dispensing, prescribing, or clinical decision-support software.
- Apache Airflow runtime deployment and DagRun execution remain pending.

## Refresh policy

Regenerate the CSVs from a newly validated project snapshot before publishing updated reporting data. For a full refresh, replace the relevant CSV snapshot with newly validated outputs. Keep prior validated snapshots separately when historical comparison is required. Avoid unintentionally appending duplicate snapshot rows.
