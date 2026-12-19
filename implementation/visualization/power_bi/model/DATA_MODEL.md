# PharmacyOS Power BI Data Model

## Imported tables

| Power BI table | Source |
|---|---|
| Executive_KPIs | executive_kpis.csv |
| Data_Quality_Summary | data_quality_summary.csv |
| Data_Quality_Findings | data_quality_findings.csv |
| Data_Quality_Evidence | data_quality_evidence.csv |
| Source_Inventory | source_inventory.csv |
| Table_Row_Counts | table_row_counts.csv |
| Data_Dictionary | data_dictionary.csv |

## Model design

The initial report uses seven independent analytical tables.

Do not create relationships between these tables merely to remove
Power BI relationship warnings. They represent different grains:

- Executive_KPIs: one row per metric.
- Data_Quality_Summary: one row per framework.
- Data_Quality_Findings: one row per finding.
- Data_Quality_Evidence: one row per evidence item.
- Source_Inventory: one row per integrated source.
- Table_Row_Counts: one row per database table.
- Data_Dictionary: one row per documented field.

Use explicit DAX measures for KPI calculations.

## Data limitations

- Operational sales and inventory tables are empty.
- RxClass membership is a stratified five-RxCUI sample.
- NPPES represents the configured pharmacy organization subset.
- ADQ status is PASS_WITH_LIMITATIONS.
- Snapshot dates must remain visible in report context.
