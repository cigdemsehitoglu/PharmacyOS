# PharmacyOS Power BI Report Blueprint

## Page 1 — Executive Overview

KPI cards:
- Integrated Sources
- Public Tables
- Database Columns
- Database Constraints
- ADQ Passed Checks
- ADQ Review Checks

Visuals:
- Database table row counts by table group
- Quality framework status
- Source integration status

## Page 2 — Product and Database Intelligence

Visuals:
- Database table row counts
- Table group distribution
- Database structure KPI cards

Note: Product-level detailed analysis requires additional product-grain
datasets. Do not infer product attributes from aggregate table counts.

## Page 3 — Source Integration

Visuals:
- Source inventory table
- Integration status by source
- Source record coverage and known gaps

Keep source limitations visible, especially RxClass sample coverage.

## Page 4 — Data Quality

Visuals:
- ADQ passed, review, and failed checks
- Quality findings table
- Soda and Great Expectations evidence
- Quality summary by framework

Display PASS_WITH_LIMITATIONS, not an unconditional PASS.

## Page 5 — Provider Intelligence

Visuals:
- NPPES source coverage
- Provider-related database table counts
- Primary taxonomy mismatch KPI

Do not imply that the dataset represents all NPPES provider categories.

## Design

- Canvas: 16:9 widescreen
- Background: light neutral
- Primary color: blue
- Secondary colors: teal and violet
- Typography: Segoe UI
- Use consistent page titles, source dates, and footnotes.
