import json
import logging
import os
import shlex
import shutil
import subprocess
import urllib.request

from datetime import datetime, timedelta, timezone
from pathlib import Path

from airflow import DAG
from airflow.exceptions import AirflowException
from airflow.providers.standard.operators.python import PythonOperator


logger = logging.getLogger("pharmacyos.airflow")


DAG_ID = "pharmacyos_quality_and_dbt_pipeline"

PROJECT_ROOT_ENV = "PHARMACYOS_PROJECT_ROOT"

COMMAND_ENV_VARS = [
    "PHARMACYOS_SODA_CONTRACTS_COMMAND",
    "PHARMACYOS_GX_SOURCE_COMMAND",
    "PHARMACYOS_DBT_STAGING_COMMAND",
    "PHARMACYOS_DBT_INTERMEDIATE_COMMAND",
    "PHARMACYOS_GX_BATCH_COMMAND",
    "PHARMACYOS_DBT_CORE_COMMAND",
    "PHARMACYOS_DBT_MARTS_COMMAND",
]


def get_project_root():
    root_value = os.environ.get(PROJECT_ROOT_ENV)

    if not root_value:
        raise AirflowException(
            f"Required environment variable is missing: "
            f"{PROJECT_ROOT_ENV}"
        )

    root = Path(root_value).expanduser().resolve()

    if not root.exists() or not root.is_dir():
        raise AirflowException(
            "Configured PharmacyOS project root does not exist."
        )

    return root


def validate_command(command_name):
    raw_command = os.environ.get(command_name, "").strip()

    if not raw_command:
        raise AirflowException(
            f"Required command is not configured: {command_name}"
        )

    try:
        arguments = shlex.split(
            raw_command,
            posix=True,
        )
    except ValueError as exc:
        raise AirflowException(
            f"Command parsing failed for {command_name}."
        ) from exc

    if not arguments:
        raise AirflowException(
            f"Command is empty: {command_name}"
        )

    executable = arguments[0]

    executable_path = Path(executable)

    if executable_path.is_absolute():
        if not executable_path.exists():
            raise AirflowException(
                f"Command executable does not exist: {command_name}"
            )
    elif shutil.which(executable) is None:
        raise AirflowException(
            f"Command executable is not available: {command_name}"
        )

    return arguments


def runtime_preflight():
    root = get_project_root()

    logger.info(
        "PharmacyOS project root verified: %s",
        root,
    )

    for command_name in COMMAND_ENV_VARS:
        arguments = validate_command(command_name)

        logger.info(
            "Command configuration verified: %s",
            command_name,
        )

        logger.info(
            "Configured executable: %s",
            Path(arguments[0]).name,
        )

    logger.info(
        "Runtime configuration preflight completed."
    )


COMMAND_TIMEOUT_SECONDS = 7200

def run_configured_command(command_env):
    root = get_project_root()
    arguments = validate_command(command_env)

    logger.info(
        "Starting configured task command: %s",
        command_env,
    )

    environment = os.environ.copy()
    environment["PYTHONUNBUFFERED"] = "1"

    try:
        result = subprocess.run(
            arguments,
            cwd=str(root),
            env=environment,
            check=True,
            text=True,
            shell=False,
            timeout=COMMAND_TIMEOUT_SECONDS,
        )

    except subprocess.TimeoutExpired as exc:
        logger.exception(
            "External command timed out. Environment key: %s",
            command_env,
        )
        raise AirflowException(
            f"Pipeline command timed out: {command_env}. "
            f"Timeout: {COMMAND_TIMEOUT_SECONDS} seconds."
        ) from exc
    except subprocess.CalledProcessError as exc:
        logger.exception(
            "External command failed. Environment key: %s",
            command_env,
        )

        raise AirflowException(
            f"Pipeline command failed: {command_env}. "
            f"Exit code: {exc.returncode}"
        ) from exc

    logger.info(
        "Configured task command completed: %s",
        command_env,
    )

    return result.returncode


def notify_failure(context):
    webhook_url = os.environ.get(
        "PHARMACYOS_ALERT_WEBHOOK_URL"
    )

    task_instance = context.get("task_instance")
    dag_run = context.get("dag_run")

    dag_id = (
        task_instance.dag_id
        if task_instance
        else DAG_ID
    )

    task_id = (
        task_instance.task_id
        if task_instance
        else "unknown"
    )

    run_id = (
        dag_run.run_id
        if dag_run
        else "unknown"
    )

    payload = {
        "project": "PharmacyOS",
        "dag_id": dag_id,
        "task_id": task_id,
        "run_id": run_id,
        "status": "FAILED",
    }

    logger.error(
        "Task failure detected. DAG=%s TASK=%s RUN=%s",
        dag_id,
        task_id,
        run_id,
    )

    if not webhook_url:
        logger.warning(
            "Alert webhook is not configured. "
            "Failure remains visible in Airflow task logs."
        )
        return

    request = urllib.request.Request(
        webhook_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(
            request,
            timeout=10,
        ) as response:
            logger.info(
                "Failure alert delivered. HTTP status: %s",
                response.status,
            )

    except Exception:
        logger.exception(
            "Failure alert delivery failed."
        )


DEFAULT_ARGS = {
    "owner": "pharmacyos-data-engineering",
    "depends_on_past": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
    "retry_exponential_backoff": True,
    "max_retry_delay": timedelta(minutes=30),
    "on_failure_callback": notify_failure,
    "execution_timeout": timedelta(hours=2, minutes=15),
}


with DAG(
    dag_id=DAG_ID,
    description=(
        "Orchestrates PharmacyOS source quality validation "
        "and sequential dbt model layers."
    ),
    default_args=DEFAULT_ARGS,
    start_date=datetime(
        2026,
        12,
        17,
        tzinfo=timezone.utc,
    ),
    schedule=None,
    catchup=False,
    max_active_runs=1,
    tags=[
        "pharmacyos",
        "data-quality",
        "great-expectations",
        "soda",
        "dbt",
    ],
) as dag:

    runtime_preflight_task = PythonOperator(
        task_id="runtime_preflight",
        python_callable=runtime_preflight,
    )

    soda_source_quality = PythonOperator(
        task_id="soda_source_quality",
        python_callable=run_configured_command,
        op_kwargs={
            "command_env": "PHARMACYOS_SODA_CONTRACTS_COMMAND",
        },
    )

    gx_source_quality = PythonOperator(
        task_id="gx_source_quality",
        python_callable=run_configured_command,
        op_kwargs={
            "command_env": "PHARMACYOS_GX_SOURCE_COMMAND",
        },
    )

    dbt_staging = PythonOperator(
        task_id="dbt_staging_build_and_test",
        python_callable=run_configured_command,
        op_kwargs={
            "command_env": "PHARMACYOS_DBT_STAGING_COMMAND",
        },
    )

    dbt_intermediate = PythonOperator(
        task_id="dbt_intermediate_build_and_test",
        python_callable=run_configured_command,
        op_kwargs={
            "command_env": "PHARMACYOS_DBT_INTERMEDIATE_COMMAND",
        },
    )

    gx_batch_quality = PythonOperator(
        task_id="gx_intermediate_batch_quality",
        python_callable=run_configured_command,
        op_kwargs={
            "command_env": "PHARMACYOS_GX_BATCH_COMMAND",
        },
    )

    dbt_core = PythonOperator(
        task_id="dbt_core_build_and_test",
        python_callable=run_configured_command,
        op_kwargs={
            "command_env": "PHARMACYOS_DBT_CORE_COMMAND",
        },
    )

    dbt_marts = PythonOperator(
        task_id="dbt_marts_build_and_test",
        python_callable=run_configured_command,
        op_kwargs={
            "command_env": "PHARMACYOS_DBT_MARTS_COMMAND",
        },
    )

    runtime_preflight_task >> [
        soda_source_quality,
        gx_source_quality,
    ]

    [
        soda_source_quality,
        gx_source_quality,
    ] >> dbt_staging

    dbt_staging >> dbt_intermediate
    dbt_intermediate >> gx_batch_quality
    gx_batch_quality >> dbt_core
    dbt_core >> dbt_marts
