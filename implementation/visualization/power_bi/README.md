# PharmacyOS — Power BI Portfolio Report

## Purpose

A pharmaceutical data engineering and intelligence portfolio report.
This is an analytical reporting layer, not a dispensing or clinical system.

## Folder structure

- data/: consolidated Excel workbook and CSV source files
- model/: data model documentation
- measures/: reusable DAX measures
- theme/: Power BI theme
- report/: report page blueprint
- documentation/: supporting documentation

## Quick start

1. Open Power BI Desktop.
2. Select Get data.
3. Select Excel workbook.
4. Open data/PharmacyOS_PowerBI_Data_Pack.xlsx.
5. Select all seven worksheets in Navigator.
6. Select Transform Data.
7. Confirm numeric data types for metric_value and row_count.
8. Select Close & Apply.
9. Import the theme from theme/PharmacyOS_Professional_Theme.json.
10. Create report pages using report/REPORT_BLUEPRINT.md.
11. Add measures from measures/PharmacyOS_Measures.dax.
12. Save the report as PharmacyOS_Intelligence_Dashboard.pbix.

## Important model guidance

The seven imported tables have different data grains.
Do not create arbitrary relationships between them.

## Data limitations

- ADQ outcome: PASS_WITH_LIMITATIONS.
- Operational sales and inventory tables are empty.
- RxClass membership represents a five-RxCUI stratified sample.
- NPPES data covers the configured pharmacy organization subset.
- Source-specific snapshot dates must be retained.

## Refresh

The workbook is a snapshot package generated from the existing
shared visualization assets. Rebuild this package after the source
assets are intentionally refreshed.

## Security

Do not include database passwords, connection strings, or .env values
in the report package.
