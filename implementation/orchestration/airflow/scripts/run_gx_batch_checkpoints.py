import csv
import json
import os
import subprocess
import sys
import time

from datetime import datetime, timezone
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[4]

GX_RUNTIME_DIR = (
    PROJECT_ROOT
    / "implementation"
    / "quality"
    / "great_expectations"
    / "runtime"
)

GX_RESULTS_DIR = (
    PROJECT_ROOT
    / "implementation"
    / "quality"
    / "great_expectations"
    / "results"
    / "postgres_batch_checkpoints"
)

AIRFLOW_ROOT = (
    PROJECT_ROOT
    / "implementation"
    / "orchestration"
    / "airflow"
)

RUN_RESULTS_DIR = (
    AIRFLOW_ROOT
    / "audit"
    / "gx_runs"
)

BATCH_SCRIPT = (
    GX_RUNTIME_DIR
    / "create_and_run_postgres_batch_checkpoints.py"
)


EXPECTED_CHECKPOINTS = {
    "RXNORM",
    "DAILYMED",
    "RXCLASS",
}


def utc_now():
    return datetime.now(
        timezone.utc
    ).isoformat()


def decode_output(value):
    if value is None:
        return ""

    if isinstance(value, str):
        return value

    return value.decode(
        "utf-8",
        errors="replace",
    )


def find_latest_batch_report(started_ns):
    files = sorted(
        GX_RESULTS_DIR.glob(
            "GX_POSTGRES_BATCH_CHECKPOINTS_*.json"
        ),
        key=lambda path: path.stat().st_mtime_ns,
        reverse=True,
    )

    fresh = [
        path
        for path in files
        if path.stat().st_mtime_ns >= started_ns - 1_000_000_000
    ]

    if not fresh:
        raise RuntimeError(
            "No new PostgreSQL GX batch Checkpoint report was generated."
        )

    return fresh[0]


def validate_batch_report(report):
    if report.get("overall_status") != "PASS":
        raise RuntimeError(
            "PostgreSQL GX batch report is not PASS."
        )

    if report.get("checkpoint_count") != 3:
        raise RuntimeError(
            "Expected exactly three PostgreSQL batch Checkpoints."
        )

    if report.get("passed_count") != 3:
        raise RuntimeError(
            "Not all PostgreSQL batch Checkpoints passed."
        )

    if report.get("non_pass_count") != 0:
        raise RuntimeError(
            "PostgreSQL batch report contains non-pass results."
        )

    if report.get("read_only_verified") is not True:
        raise RuntimeError(
            "PostgreSQL read-only verification is missing."
        )

    actual_models = {
        item.get("model")
        for item in report.get("runs", [])
    }

    if actual_models != EXPECTED_CHECKPOINTS:
        raise RuntimeError(
            "Unexpected PostgreSQL batch checkpoint coverage."
        )

    for item in report.get("runs", []):
        if (
            item.get("success") is not True
            or item.get("status") != "PASS"
        ):
            raise RuntimeError(
                "A PostgreSQL GX batch Checkpoint did not pass."
            )


def main():

    required_env = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
    ]

    missing = [
        key
        for key in required_env
        if not os.environ.get(key)
    ]

    if missing:
        raise RuntimeError(
            "Missing database environment variables: "
            + ", ".join(missing)
        )

    if not BATCH_SCRIPT.is_file():
        raise FileNotFoundError(BATCH_SCRIPT)

    started_ns = time.time_ns()

    command = [
        sys.executable,
        str(BATCH_SCRIPT),
    ]

    result = subprocess.run(
        command,
        cwd=str(PROJECT_ROOT),
        env=os.environ.copy(),
        capture_output=True,
        text=False,
        timeout=600,
        shell=False,
    )

    stdout = decode_output(result.stdout)
    stderr = decode_output(result.stderr)

    if result.returncode != 0:
        raise RuntimeError(
            "GX PostgreSQL batch script failed. "
            + stderr[-2000:]
        )

    source_report_path = find_latest_batch_report(
        started_ns
    )

    report = json.loads(
        source_report_path.read_text(
            encoding="utf-8"
        )
    )

    validate_batch_report(report)

    RUN_RESULTS_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    timestamp = datetime.now(
        timezone.utc
    ).strftime("%Y%m%d_%H%M%S")

    wrapper_report = {
        "timestamp_utc": utc_now(),
        "gx_version": report.get("gx_version"),
        "source_report": str(source_report_path),
        "overall_status": "PASS",
        "checkpoint_count": 3,
        "passed_count": 3,
        "non_pass_count": 0,
        "read_only_verified": True,
        "runs": report.get("runs", []),
    }

    json_path = (
        RUN_RESULTS_DIR
        / f"GX_BATCH_AIRFLOW_{timestamp}.json"
    )

    csv_path = (
        RUN_RESULTS_DIR
        / f"GX_BATCH_AIRFLOW_{timestamp}.csv"
    )

    log_path = (
        RUN_RESULTS_DIR
        / f"GX_BATCH_AIRFLOW_{timestamp}.log"
    )

    json_path.write_text(
        json.dumps(
            wrapper_report,
            indent=2,
            default=str,
        ),
        encoding="utf-8",
    )

    with csv_path.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "model",
                "checkpoint",
                "success",
                "status",
                "started_at_utc",
                "finished_at_utc",
            ],
            extrasaction="ignore",
        )

        writer.writeheader()
        writer.writerows(
            wrapper_report["runs"]
        )

    log_path.write_text(
        stdout + "\n" + stderr,
        encoding="utf-8",
        newline="\n",
    )

    print("OVERALL_STATUS: PASS")
    print("CHECKPOINT_COUNT: 3")
    print("PASSED_COUNT: 3")
    print("SOURCE_REPORT:", source_report_path)
    print("JSON_REPORT:", json_path)
    print("CSV_REPORT:", csv_path)
    print("LOG_FILE:", log_path)

    return 0


if __name__ == "__main__":
    sys.exit(main())
