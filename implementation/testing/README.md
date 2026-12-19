# PharmacyOS Testing Strategy

- `python/`: pytest tests for Python transformations, matching, parsing, and helper functions.
- `integration/`: reviewed integration tests for database connectivity and schema/model behavior.
- `data_quality/`: controlled cross-source, batch-level, and reconciliation tests.

Tests that connect to PostgreSQL must explicitly request a read-only transaction unless a separately approved migration test requires an isolated disposable database. Never use the production source schema as a destructive test target.
