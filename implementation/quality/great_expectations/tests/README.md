# Great Expectations Automated Tests

## Purpose

This test suite validates the implemented PharmacyOS Great Expectations runtime.
Tests are designed to run without modifying PostgreSQL tables or source data.

## Environment

- Python 3.12.16
- Great Expectations 1.25.0
- pytest 9.2.0
- SQLAlchemy

## Test modules

| File | Responsibility |
|---|---|
| conftest.py | Runtime module loading and shared fixtures |
| test_bootstrap.py | Environment and read-only connection safeguards |
| test_source_quality.py | Source-quality report generation and error handling |
| test_schema_profile.py | Static schema query and read-only contract checks |

## Run tests

Run from the project root:

```powershell
implementation\.venv-gx\Scripts\python.exe -m pytest implementation\quality\great_expectations\tests -v
```

## Safety boundaries

- Database connections are mocked in unit tests.
- No live PostgreSQL connection is required.
- Report files use pytest temporary directories.
- The schema profiler is inspected statically and is not executed.
- Tests do not validate live database contents.

## Implementation boundary

The tests cover the currently implemented connection and source-quality runtime.
The expectation catalog remains DESIGN_ONLY until approved baselines, policies,
suites, and checkpoints are implemented and validated.
