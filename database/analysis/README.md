# Database Analysis

## Purpose

This directory contains SQL-based exploratory data analysis queries.

## Analysis Modules

1. Product Portfolio Analysis
2. Active Ingredient Analysis
3. Dosage Form Analysis
4. Route Analysis
5. Manufacturer Analysis
6. DailyMed Label Analysis
7. Product Package Analysis
8. Strength Analysis
9. NPPES Provider Analysis
10. Cross-Dataset Analysis

## Execution

Execute scripts against the PostgreSQL analysis database.

Review table and column definitions before running queries.

## Data Integrity

- Do not infer FDA approval from NDC listing.
- Do not assume NPPES registration proves current licensure.
- Do not create unsupported relationships between datasets.
- Do not synthesize missing ingredient information.