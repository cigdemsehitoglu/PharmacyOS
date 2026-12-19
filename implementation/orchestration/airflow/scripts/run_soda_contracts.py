import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
import time

from datetime import datetime, timezone
from pathlib import Path


REQUIRED_DATABASE_ENV = [
    "DB_HOST",
    "DB_PORT",
    "DB_NAME",
    "DB_USER",
    "DB_PASSWORD",
]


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
    text = decode_output(value)

    for key in REQUIRED_DATABASE_ENV:
        secret = os.environ.get(key)

        if secret:
            text = text.replace(
                secret,
                "***REDACTED***",
            )

    return text


def classify_exit_code(return_code):
    if return_code == 0:
        return "PASS"

    return "NONZERO_EXIT"


def build_command(
    executable,
    data_source_config,
    contract_file,
):
    return [
        str(executable),
        "contract",
        "verify",
        "-ds",
        str(data_source_config),
        "-c",
        str(contract_file),
    ]


def resolve_executable(executable):
    candidate = Path(executable)

    if candidate.is_absolute() or (
        "/" in executable or "\\" in executable
    ):
        if not candidate.exists():
            raise FileNotFoundError(
                "Soda CLI executable was not found."
            )

        return str(candidate.resolve())

    resolved = shutil.which(executable)

    if not resolved:
        raise FileNotFoundError(
            "Soda CLI executable is not available in PATH."
        )

    return resolved


def validate_runtime_environment():
    missing = [
        key
        for key in REQUIRED_DATABASE_ENV
        if not os.environ.get(key)
    ]

    if missing:
        raise RuntimeError(
            "Missing required database environment variables: "
            + ", ".join(missing)
        )


def validate_read_only_config(config_path):
    content = config_path.read_text(
        encoding="utf-8"
    )

    normalized = content.lower().replace(
        " ",
        "",
    )

    if "default_transaction_read_only=on" not in normalized:
        raise RuntimeError(
            "Soda data source configuration does not contain "
            "the required read-only transaction option."
        )


def run_one_contract(
    executable,
    data_source_config,
    contract_file,
    results_dir,
    project_root,
    timeout_seconds,
):
    started_at = utc_now()
    start_clock = time.perf_counter()

    command = build_command(
        executable,
        data_source_config,
        contract_file,
    )

    return_code = None
    execution_status = None
    error_message = None

    stdout_text = ""
    stderr_text = ""

    try:
        result = subprocess.run(
            command,
            cwd=str(project_root),
            env=os.environ.copy(),
            capture_output=True,
            text=False,
            timeout=timeout_seconds,
            shell=False,
        )

        return_code = result.returncode

        stdout_text = redact_text(
            result.stdout
        )

        stderr_text = redact_text(
            result.stderr
        )

        execution_status = classify_exit_code(
            return_code
        )

    except subprocess.TimeoutExpired as exc:
        execution_status = "TIMEOUT"
        stdout_text = redact_text(exc.stdout)
        stderr_text = redact_text(exc.stderr)

        error_message = (
            f"Contract execution exceeded "
            f"{timeout_seconds} seconds."
        )

    except Exception as exc:
        execution_status = "EXECUTION_ERROR"
        error_message = (
            type(exc).__name__
            + ": "
            + str(exc)
        )

    duration_seconds = round(
        time.perf_counter() - start_clock,
        3,
    )

    finished_at = utc_now()

    log_path = (
        results_dir
        / f"{contract_file.stem}.log"
    )

    log_content = "\n".join([
        f"CONTRACT: {contract_file.name}",
        f"STARTED_AT_UTC: {started_at}",
        f"FINISHED_AT_UTC: {finished_at}",
        f"RETURN_CODE: {return_code}",
        f"EXECUTION_STATUS: {execution_status}",
        f"DURATION_SECONDS: {duration_seconds}",
        f"ERROR_MESSAGE: {error_message or ''}",
        "",
        "---------------- STDOUT ----------------",
        stdout_text,
        "",
        "---------------- STDERR ----------------",
        stderr_text,
    ])

    log_path.write_text(
        log_content,
        encoding="utf-8",
        newline="\n",
    )

    return {
        "contract": contract_file.name,
        "dataset": "",
        "started_at_utc": started_at,
        "finished_at_utc": finished_at,
        "duration_seconds": duration_seconds,
        "return_code": return_code,
        "execution_status": execution_status,
        "error_message": error_message or "",
        "log_file": str(log_path),
    }


def write_reports(
    records,
    results_dir,
):
    timestamp = datetime.now(
        timezone.utc
    ).strftime("%Y%m%d_%H%M%S")

    csv_path = (
        results_dir
        / f"SODA_CONTRACT_RUN_{timestamp}.csv"
    )

    json_path = (
        results_dir
        / f"SODA_CONTRACT_RUN_{timestamp}.json"
    )

    markdown_path = (
        results_dir
        / f"SODA_CONTRACT_RUN_{timestamp}.md"
    )

    fieldnames = [
        "contract",
        "dataset",
        "started_at_utc",
        "finished_at_utc",
        "duration_seconds",
        "return_code",
        "execution_status",
        "error_message",
        "log_file",
    ]

    with csv_path.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
        )
        writer.writeheader()
        writer.writerows(records)

    passed = sum(
        item["execution_status"] == "PASS"
        for item in records
    )

    failed = len(records) - passed

    overall_status = (
        "PASS"
        if records and failed == 0
        else "FAIL_OR_REVIEW"
    )

    summary = {
        "timestamp_utc": utc_now(),
        "overall_status": overall_status,
        "contract_count": len(records),
        "passed_count": passed,
        "non_pass_count": failed,
        "records": records,
    }

    json_path.write_text(
        json.dumps(
            summary,
            indent=2,
        ),
        encoding="utf-8",
    )

    lines = [
        "# PharmacyOS Soda Contract Verification",
        "",
        f"- Timestamp UTC: {summary['timestamp_utc']}",
        f"- Overall status: {overall_status}",
        f"- Total contracts: {len(records)}",
        f"- Passed: {passed}",
        f"- Non-pass: {failed}",
        "",
        "| Contract | Exit code | Status | Duration (s) |",
        "|---|---:|---|---:|",
    ]

    for item in records:
        lines.append(
            "| "
            + item["contract"]
            + " | "
            + str(item["return_code"])
            + " | "
            + item["execution_status"]
            + " | "
            + str(item["duration_seconds"])
            + " |"
        )

    lines.extend([
        "",
        "## Execution boundary",
        "",
        "- Existing contract files were not modified.",
        "- The runner performed local Soda contract verification.",
        "- No database schema migration was performed.",
        "",
    ])

    markdown_path.write_text(
        "\n".join(lines),
        encoding="utf-8",
        newline="\n",
    )

    return {
        "overall_status": overall_status,
        "passed_count": passed,
        "non_pass_count": failed,
        "csv": str(csv_path),
        "json": str(json_path),
        "markdown": str(markdown_path),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=(
            "Run all PharmacyOS Soda v4 data contracts."
        )
    )

    parser.add_argument(
        "--soda-cli",
        default=os.environ.get(
            "PHARMACYOS_SODA_CLI",
            "soda",
        ),
    )

    parser.add_argument(
        "--data-source-config",
        default=os.environ.get(
            "PHARMACYOS_SODA_DATA_SOURCE_CONFIG"
        ),
    )

    parser.add_argument(
        "--contracts-dir",
        default=os.environ.get(
            "PHARMACYOS_SODA_CONTRACTS_DIR"
        ),
    )

    parser.add_argument(
        "--results-dir",
        default=os.environ.get(
            "PHARMACYOS_SODA_RESULTS_DIR"
        ),
    )

    parser.add_argument(
        "--project-root",
        default=os.environ.get(
            "PHARMACYOS_PROJECT_ROOT",
            str(Path.cwd()),
        ),
    )

    parser.add_argument(
        "--timeout-seconds",
        type=int,
        default=int(
            os.environ.get(
                "PHARMACYOS_SODA_TIMEOUT_SECONDS",
                "180",
            )
        ),
    )

    parser.add_argument(
        "--expected-contract-count",
        type=int,
        default=int(
            os.environ.get(
                "PHARMACYOS_SODA_EXPECTED_CONTRACT_COUNT",
                "7",
            )
        ),
    )

    args = parser.parse_args(argv)

    validate_runtime_environment()

    if not args.data_source_config:
        raise RuntimeError(
            "Soda data source configuration path is not configured."
        )

    if not args.contracts_dir:
        raise RuntimeError(
            "Soda contracts directory is not configured."
        )

    if not args.results_dir:
        raise RuntimeError(
            "Soda results directory is not configured."
        )

    project_root = Path(
        args.project_root
    ).resolve()

    data_source_config = Path(
        args.data_source_config
    ).resolve()

    contracts_dir = Path(
        args.contracts_dir
    ).resolve()

    results_dir = Path(
        args.results_dir
    ).resolve()

    if not project_root.is_dir():
        raise RuntimeError(
            "Project root does not exist."
        )

    if not data_source_config.is_file():
        raise RuntimeError(
            "Soda data source configuration was not found."
        )

    if not contracts_dir.is_dir():
        raise RuntimeError(
            "Soda contracts directory was not found."
        )

    validate_read_only_config(
        data_source_config
    )

    executable = resolve_executable(
        args.soda_cli
    )

    contract_files = sorted(
        list(contracts_dir.glob("*.yml"))
        + list(contracts_dir.glob("*.yaml"))
    )

    if len(contract_files) != args.expected_contract_count:
        raise RuntimeError(
            f"Expected {args.expected_contract_count} Soda contracts, "
            f"found {len(contract_files)}."
        )

    results_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    print("SODA_EXECUTABLE:", executable)
    print("CONTRACT_COUNT:", len(contract_files))
    print("DATA_SOURCE_CONFIG:", data_source_config)
    print("READ_ONLY_CONFIG: VERIFIED")

    records = []

    for index, contract_file in enumerate(
        contract_files,
        start=1,
    ):
        print(
            f"\n[{index}/{len(contract_files)}] "
            f"VERIFYING: {contract_file.name}",
            flush=True,
        )

        record = run_one_contract(
            executable=executable,
            data_source_config=data_source_config,
            contract_file=contract_file,
            results_dir=results_dir,
            project_root=project_root,
            timeout_seconds=args.timeout_seconds,
        )

        records.append(record)

        print(
            "RESULT:",
            record["execution_status"],
            "| EXIT_CODE:",
            record["return_code"],
            "| DURATION_SECONDS:",
            record["duration_seconds"],
            flush=True,
        )

    report = write_reports(
        records,
        results_dir,
    )

    print("\nSODA_CONTRACT_RUN_SUMMARY")
    print("OVERALL_STATUS:", report["overall_status"])
    print("PASSED:", report["passed_count"])
    print("NON_PASS:", report["non_pass_count"])
    print("CSV:", report["csv"])
    print("JSON:", report["json"])
    print("MARKDOWN:", report["markdown"])

    if report["overall_status"] != "PASS":
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
