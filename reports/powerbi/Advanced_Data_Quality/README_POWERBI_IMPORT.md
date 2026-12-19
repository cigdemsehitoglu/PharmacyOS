# PharmacyOS — Advanced Data Quality Power BI package

Prepared: 2026-12-15 19:49

## Contents
- Eight source CSV tables
- Eight Power Query M files
- DAX measures

## Native PBIX status
A native `.pbix` file has NOT been generated or validated by this workflow.
Open Power BI Desktop, load the eight queries, add the DAX measures, build
the report pages, and save as `PharmacyOS_Advanced_Data_Quality.pbix`.

## Suggested report pages
- Executive Quality
- Quality Dimensions
- FDA Reconciliation
- DailyMed Reconciliation
- Referential Integrity
- Soda Contracts

## Evidence
- Overall: PASS_WITH_LIMITATIONS
- Findings: 12 PASS, 3 REVIEW, 0 FAIL
- Soda: 7/7 PASS

The three REVIEW limitations must remain visible and must not be silently
converted to PASS.
