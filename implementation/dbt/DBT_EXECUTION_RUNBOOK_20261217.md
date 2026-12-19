# PharmacyOS dbt Execution Runbook

## Runtime

- dbt-core: 1.11.17
- dbt-postgres: 1.11.0
- Python: isolated 3.12.16 environment
- Project: implementation/dbt
- Profile: %LOCALAPPDATA%/PharmacyOS/dbt_profiles
- Credentials: environment variables only.

## Execution order

staging -> intermediate -> core -> marts

## PowerShell environment

```powershell
$ProjectRoot = "E:\Projects\pharmacy-management-system"
$DbtExe = "$ProjectRoot\implementation\.venv-dbt\Scripts\dbt.exe"
$DbtProject = "$ProjectRoot\implementation\dbt"
$ProfilesDir = "$env:LOCALAPPDATA\PharmacyOS\dbt_profiles"
```

## Connection verification

```powershell
& $DbtExe debug --project-dir $DbtProject --profiles-dir $ProfilesDir --target dev
```

## Offline parse

```powershell
& $DbtExe parse --project-dir $DbtProject --profiles-dir $ProfilesDir --target dev
```

## Layer deployment

Deploy upstream layers before downstream layers.
Select the intended layer; do not rerun upstream models unnecessarily.

```powershell
& $DbtExe run --project-dir $DbtProject --profiles-dir $ProfilesDir --target dev --select path:models/staging
& $DbtExe run --project-dir $DbtProject --profiles-dir $ProfilesDir --target dev --select path:models/intermediate
& $DbtExe run --project-dir $DbtProject --profiles-dir $ProfilesDir --target dev --select path:models/core
& $DbtExe run --project-dir $DbtProject --profiles-dir $ProfilesDir --target dev --select path:models/marts
```

## Layer tests

| Layer | Models | Tests |
|---|---:|---:|
| Staging | 21 | 161 |
| Intermediate | 4 | 20 |
| Core | 8 | 36 |
| Marts | 5 | 25 |
| Total | 38 | 242 |

Run layer tests with the corresponding path selection.
Use cautious indirect selection for Core.
Use eager indirect selection for Marts to include three cross-layer reconciliation tests.

```powershell
& $DbtExe test --project-dir $DbtProject --profiles-dir $ProfilesDir --target dev --select path:models/staging
& $DbtExe test --project-dir $DbtProject --profiles-dir $ProfilesDir --target dev --select path:models/intermediate --indirect-selection cautious
& $DbtExe test --project-dir $DbtProject --profiles-dir $ProfilesDir --target dev --select path:models/core --indirect-selection cautious
& $DbtExe test --project-dir $DbtProject --profiles-dir $ProfilesDir --target dev --select path:models/marts --indirect-selection eager
```

## Migration safety

- Migration 001 has already been applied.
- Inspect the migration ledger before future schema changes.
- Verify database target, schema state and read/write mode.
- Do not drop schemas containing deployed views.
- Never use destructive CASCADE rollback.
- Do not assume old design documents describe the current database state.

## Operational safeguards

- Never expose credentials.
- Do not use full-refresh without review.
- Do not modify public source tables through dbt.
- Preserve Soda contracts.
- Maintain execution logs and backups.
- Prefer targeted model repair to full project reruns.

## Verified execution state

- Staging: 161/161 PASS.
- Intermediate: 20/20 PASS.
- Core: 36/36 PASS.
- Marts: 25/25 PASS.
- Total: 242/242 PASS across layer-scoped executions.

Airflow scheduling is not yet deployed or verified.
