# PharmacyOS dbt Implementation Notes

## Existing project status

- Project name/profile: `pharmacyos_dwh`.
- Adapter environment: isolated Python 3.12.16 virtual environment.
- Verified package versions: dbt-core 1.11.17 and dbt-postgres 1.11.0.
- 21 staging models and 4 intermediate models are present.
- Latest offline parse: 25 models and 181 tests; parse succeeded.
- The four intermediate joins passed the read-only cardinality review.
- No `dbt run`, `dbt build`, or database-connected dbt test has been executed.

## Safe execution sequence (future approved run)

1. Review the target-schema migration and execute it only after approval.
2. Configure a real dbt profile using environment variables; never commit credentials.
3. Run `dbt debug` only after the profile has been reviewed and environment variables are set.
4. Run `dbt compile`/`dbt run` in a reviewed target database/schema.
5. Run dbt tests and compare row counts, keys, and source relations.
6. Add core models only after ingredient, NDC, manufacturer, and evidence rules are approved.
7. Add marts after KPI definitions and consumers are agreed.

Use `profiles.example.yml` as a template. It is not an active profile and must not replace the existing `profiles.yml`.
