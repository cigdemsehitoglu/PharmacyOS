# Airflow Deployment Decision

Airflow is not installed in this workspace. The previous environment inspection found no Docker executable and no WSL installation. Native Windows deployment is not the selected path.

Before deployment:

1. Provision a supported Linux/container runtime.
2. Select and pin an Airflow release compatible with the selected Python version.
3. Use the official constraints file for that exact Airflow release and Python version.
4. Configure the metadata database, executor, logging, secrets, and DAG volume.
5. Keep the PharmacyOS PostgreSQL connection in a managed Airflow Connection or secret backend.
6. Test DAG parsing and task isolation before enabling schedules.

Do not install Airflow now. The DAG uses the Airflow 3 public Task SDK namespace and will require a compatible Airflow 3 deployment.
