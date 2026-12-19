import argparse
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


SOURCE_SCRIPT = (
    GX_RUNTIME_DIR
    / "run_source_quality.py"
)

SOURCE_RESULT_PATTERN = "GX_SOURCE_QUALITY_CHECKS_*.csv"


SOURCE_CHECKPOINTS = {
    "FDA": {
        "checkpoint": "pharmacyos_fda_source_result_v1_checkpoint",
        "asset": "gx_source_quality_results_fda",
        "batch_definition": "fda_whole_dataframe",
        "checks": [
            "PRODUCT_ID_NULL",
            "PRODUCT_ID_DUPLICATES",
            "PACKAGE_PRODUCT_ORPHANS",
        ],
    },
    "DAILYMED": {
        "checkpoint": "pharmacyos_dailymed_source_result_v1_checkpoint",
        "asset": "gx_source_quality_results_dailymed",
        "batch_definition": "dailymed_whole_dataframe",
        "checks": [
            "DAILYMED_LABEL_PRODUCT_NULL_KEYS",
            "DAILYMED_MISSING_TITLES",
        ],
    },
    "NPPES": {
        "checkpoint": "pharmacyos_nppes_source_result_v1_checkpoint",
        "asset": "gx_source_quality_results_nppes",
        "batch_definition": "nppes_whole_dataframe",
        "checks": [
            "NPPES_NPI_DUPLICATES",
            "NPPES_NPI_NULL_KEYS",
        ],
    },
    "RXCLASS": {
        "checkpoint": "pharmacyos_rxclass_source_result_v1_checkpoint",
        "asset": "gx_source_quality_results_rxclass",
        "batch_definition": "rxclass_whole_dataframe",
        "checks": [
            "RXCLASS_MISSING_SAMPLE_SCOPE",
            "RXCLASS_MISSING_VERSION_STATUS",
        ],
    },
    "RXNORM": {
        "checkpoint": "pharmacyos_rxnorm_source_result_v1_checkpoint",
        "asset": "gx_source_quality_results_rxnorm",
        "batch_definition": "rxnorm_whole_dataframe",
        "checks": [
            "RXNORM_CONCEPT_NULL_KEYS",
            "RXNORM_CROSSWALK_MISSING_NORMALIZED_NDC",
        ],
    },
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


def redact_text(value):
    result = decode_output(value)

    for key in [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
    ]:
        secret = os.environ.get(key)

        if secret:
            result = result.replace(
                secret,
                "***REDACTED***",
            )

    return result


def build_source_command(python_executable, source_script):
    return [
        str(python_executable),
        str(source_script),
    ]


def classify_source_statuses(statuses):
    normalized = [
        str(status).strip().upper()
        for status in statuses
    ]

    allowed = {"PASS", "REVIEW"}
    unexpected = sorted(
        set(normalized) - allowed
    )

    pass_count = normalized.count("PASS")
    review_count = normalized.count("REVIEW")
    fail_count = len(normalized) - pass_count - review_count

    return {
        "pass_count": pass_count,
        "review_count": review_count,
        "fail_count": fail_count,
        "unexpected_statuses": unexpected,
        "status": (
            "FAIL"
            if fail_count > 0 or unexpected
            else (
                "PASS_WITH_REVIEW"
                if review_count > 0
                else "PASS"
            )
        ),
    }


def resolve_source_groups(dataframe):
    if "check_name" not in dataframe.columns:
        raise RuntimeError(
            "Source quality CSV does not contain check_name."
        )

    if "check_status" not in dataframe.columns:
        raise RuntimeError(
            "Source quality CSV does not contain check_status."
        )

    if dataframe["check_name"].duplicated().any():
        raise RuntimeError(
            "Duplicate check_name records were found."
        )

    expected_checks = {
        check
        for group in SOURCE_CHECKPOINTS.values()
        for check in group["checks"]
    }

    actual_checks = set(
        dataframe["check_name"].astype(str)
    )

    missing = sorted(
        expected_checks - actual_checks
    )

    unexpected = sorted(
        actual_checks - expected_checks
    )

    if missing or unexpected:
        raise RuntimeError(
            "Source check inventory mismatch. "
            f"Missing={missing}; Unexpected={unexpected}"
        )

    groups = {}

    for group_name, config in SOURCE_CHECKPOINTS.items():
        groups[group_name] = dataframe[
            dataframe["check_name"].isin(
                config["checks"]
            )
        ].copy()

        groups[group_name]["source"] = group_name

        if len(groups[group_name]) != len(config["checks"]):
            raise RuntimeError(
                f"Unexpected check count for {group_name}."
            )

    return groups


def get_latest_source_result(started_ns):
    candidates = sorted(
        GX_RESULTS_DIR.glob(SOURCE_RESULT_PATTERN),
        key=lambda path: path.stat().st_mtime_ns,
        reverse=True,
    )

    fresh_candidates = [
        path
        for path in candidates
        if path.stat().st_mtime_ns >= started_ns - 1_000_000_000
    ]

    if not fresh_candidates:
        raise RuntimeError(
            "No new source quality CSV was generated "
            "by run_source_quality.py."
        )

    return fresh_candidates[0]


def run_source_quality_sql():
    if not SOURCE_SCRIPT.is_file():
        raise FileNotFoundError(SOURCE_SCRIPT)

    required_env = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
    ]

    missing_env = [
        key
        for key in required_env
        if not os.environ.get(key)
    ]

    if missing_env:
        raise RuntimeError(
            "Missing database environment variables: "
            + ", ".join(missing_env)
        )

    started_ns = time.time_ns()

    command = build_source_command(
        sys.executable,
        SOURCE_SCRIPT,
    )

    result = subprocess.run(
        command,
        cwd=str(PROJECT_ROOT),
        env=os.environ.copy(),
        capture_output=True,
        text=False,
        timeout=600,
        shell=False,
    )

    stdout = redact_text(result.stdout)
    stderr = redact_text(result.stderr)

    if result.returncode != 0:
        raise RuntimeError(
            "run_source_quality.py failed with exit code "
            f"{result.returncode}. "
            + stderr[-1500:]
        )

    source_csv = get_latest_source_result(
        started_ns
    )

    import pandas as pd

    dataframe = pd.read_csv(source_csv)

    if dataframe.empty:
        raise RuntimeError(
            "Source quality CSV is empty."
        )

    status_summary = classify_source_statuses(
        dataframe["check_status"].tolist()
    )

    if status_summary["status"] == "FAIL":
        raise RuntimeError(
            "Source quality query returned FAIL or "
            "unexpected statuses."
        )

    return {
        "source_csv": source_csv,
        "dataframe": dataframe,
        "status_summary": status_summary,
        "stdout": stdout,
        "stderr": stderr,
    }


def get_validation_success(checkpoint_result):
    direct_success = getattr(
        checkpoint_result,
        "success",
        None,
    )

    if isinstance(direct_success, bool):
        return direct_success

    run_results = getattr(
        checkpoint_result,
        "run_results",
        {},
    )

    successes = []

    if isinstance(run_results, dict):
        for item in run_results.values():
            validation_result = getattr(
                item,
                "validation_result",
                None,
            )

            if validation_result is None:
                continue

            success = getattr(
                validation_result,
                "success",
                None,
            )

            if isinstance(success, bool):
                successes.append(success)

    if successes:
        return all(successes)

    return None


def run_existing_source_checkpoints(dataframe):
    import great_expectations as gx
    import pandas as pd

    from sqlalchemy.engine import URL
    from dotenv import dotenv_values

    env_file = PROJECT_ROOT / ".env"

    values = dotenv_values(env_file)

    required = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
    ]

    missing = [
        key
        for key in required
        if not values.get(key)
    ]

    if missing:
        raise RuntimeError(
            "Missing database variables for GX context: "
            + ", ".join(missing)
        )

    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username=values["DB_USER"],
        password=values["DB_PASSWORD"],
        host=values["DB_HOST"],
        port=int(values["DB_PORT"]),
        database=values["DB_NAME"],
        query={
            "options": "-c default_transaction_read_only=on"
        },
    )

    os.environ[
        "PHARMACYOS_GX_POSTGRES_CONNECTION_STRING"
    ] = connection_url.render_as_string(
        hide_password=False
    )

    context = gx.get_context(
        context_root_dir=str(
            PROJECT_ROOT
            / "implementation"
            / "quality"
            / "gx"
        )
    )

    groups = resolve_source_groups(
        dataframe
    )

    records = []

    for group_name, config in SOURCE_CHECKPOINTS.items():

        checkpoint_name = config["checkpoint"]

        checkpoint = context.checkpoints.get(
            checkpoint_name
        )

        group_dataframe = groups[group_name]

        if not isinstance(group_dataframe, pd.DataFrame):
            raise RuntimeError(
                f"Invalid DataFrame for {group_name}."
            )

        run_started = utc_now()

        result = checkpoint.run(
            batch_parameters={
                "dataframe": group_dataframe
            }
        )

        success = get_validation_success(
            result
        )

        if success is not True:
            raise RuntimeError(
                f"Existing source Checkpoint did not pass: "
                f"{checkpoint_name}. "
                f"Result type: {type(result).__name__}"
            )

        records.append({
            "source_group": group_name,
            "checkpoint": checkpoint_name,
            "row_count": len(group_dataframe),
            "check_names": config["checks"],
            "started_at_utc": run_started,
            "status": "PASS",
            "success": True,
        })

    return records, gx.__version__


def write_source_report(
    source_result,
    checkpoint_records,
    gx_version,
):
    RUN_RESULTS_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    timestamp = datetime.now(
        timezone.utc
    ).strftime("%Y%m%d_%H%M%S")

    status_summary = source_result["status_summary"]

    report = {
        "timestamp_utc": utc_now(),
        "gx_version": gx_version,
        "source_csv": str(source_result["source_csv"]),
        "source_check_count": len(
            source_result["dataframe"]
        ),
        "source_status_summary": status_summary,
        "checkpoint_count": len(checkpoint_records),
        "checkpoint_passed_count": sum(
            item["status"] == "PASS"
            for item in checkpoint_records
        ),
        "checkpoints": checkpoint_records,
        "overall_status": (
            "PASS"
            if (
                status_summary["status"] != "FAIL"
                and len(checkpoint_records) == 5
                and all(
                    item["status"] == "PASS"
                    for item in checkpoint_records
                )
            )
            else "FAIL"
        ),
    }

    prefix = (
        RUN_RESULTS_DIR
        / f"GX_SOURCE_QUALITY_AIRFLOW_{timestamp}"
    )

    json_path = Path(
        str(prefix) + ".json"
    )

    csv_path = Path(
        str(prefix) + ".csv"
    )

    markdown_path = Path(
        str(prefix) + ".md"
    )

    json_path.write_text(
        json.dumps(
            report,
            indent=2,
            default=str,
        ),
        encoding="utf-8",
    )

    fieldnames = [
        "source_group",
        "checkpoint",
        "row_count",
        "status",
        "success",
        "started_at_utc",
    ]

    with csv_path.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
            extrasaction="ignore",
        )

        writer.writeheader()
        writer.writerows(checkpoint_records)

    lines = [
        "# PharmacyOS Great Expectations Source Quality",
        "",
        f"- Timestamp UTC: {report['timestamp_utc']}",
        f"- GX version: {gx_version}",
        f"- Overall status: {report['overall_status']}",
        f"- Source SQL checks: {report['source_check_count']}",
        f"- PASS: {status_summary['pass_count']}",
        f"- REVIEW: {status_summary['review_count']}",
        f"- FAIL: {status_summary['fail_count']}",
        f"- Source Checkpoints: {len(checkpoint_records)}",
        "",
        "| Source | Checkpoint | Rows | Result |",
        "|---|---|---:|---|",
    ]

    for item in checkpoint_records:
        lines.append(
            f"| {item['source_group']} "
            f"| {item['checkpoint']} "
            f"| {item['row_count']} "
            f"| {item['status']} |"
        )

    lines.extend([
        "",
        "## Status semantics",
        "",
        "- PASS indicates a successful source control.",
        "- REVIEW is preserved as a policy review state.",
        "- REVIEW is not automatically converted to FAIL.",
        "- Any FAIL or unexpected status blocks the runner.",
        "",
    ])

    markdown_path.write_text(
        "\n".join(lines),
        encoding="utf-8",
    )

    return report, {
        "json": str(json_path),
        "csv": str(csv_path),
        "markdown": str(markdown_path),
    }


def main():
    print("PHARMACYOS_GX_SOURCE_QUALITY")
    print("PROJECT_ROOT:", PROJECT_ROOT)

    source_result = run_source_quality_sql()

    print(
        "SOURCE_SQL_STATUS:",
        source_result["status_summary"]["status"],
    )

    print(
        "SOURCE_SQL_CSV:",
        source_result["source_csv"],
    )

    checkpoint_records, gx_version = (
        run_existing_source_checkpoints(
            source_result["dataframe"]
        )
    )

    report, files = write_source_report(
        source_result,
        checkpoint_records,
        gx_version,
    )

    print("GX_VERSION:", gx_version)
    print(
        "SOURCE_CHECKPOINT_COUNT:",
        report["checkpoint_count"],
    )
    print(
        "SOURCE_CHECKPOINT_PASSED:",
        report["checkpoint_passed_count"],
    )
    print(
        "OVERALL_STATUS:",
        report["overall_status"],
    )

    for name, path in files.items():
        print(name.upper() + "_REPORT:", path)

    if report["overall_status"] != "PASS":
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
