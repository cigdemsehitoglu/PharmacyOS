# ETL run tracking and audit utilities

from datetime import datetime, timezone
from pathlib import Path
import json

from src.etl.common.config import LOG_DIR
from src.etl.common.logging_config import setup_logger

logger = setup_logger("pharmacy_audit")

AUDIT_DIR = Path(LOG_DIR) / "audit"
AUDIT_FILE = AUDIT_DIR / "etl_runs.jsonl"


def record_etl_run(
    source: str,
    source_file: str,
    status: str,
    records_read: int = 0,
    records_accepted: int = 0,
    records_rejected: int = 0,
    error_message: str | None = None,
    started_at: datetime | None = None,
    *,
    batch_id: str | None = None,
    source_version: str | None = None,
    run_mode: str | None = None,
    watermark_before: str | None = None,
    watermark_after: str | None = None,
    records_new: int | None = None,
    records_changed: int | None = None,
    records_unchanged: int | None = None,
    records_loaded: int | None = None,
) -> dict:
    """Record an ETL execution as one JSON Lines entry."""

    allowed_sources = {"fda", "dailymed", "nppes"}
    allowed_statuses = {"success", "failed", "partial"}

    if source not in allowed_sources:
        raise ValueError(f"Unsupported source: {source}")

    if status not in allowed_statuses:
        raise ValueError(f"Unsupported status: {status}")

    if min(
        records_read,
        records_accepted,
        records_rejected,
    ) < 0:
        raise ValueError("Record counts cannot be negative.")

    started_at = started_at or datetime.now(timezone.utc)
    finished_at = datetime.now(timezone.utc)

    audit_record = {
        "source": source,
        "source_file": source_file,
        "status": status,
        "records_read": records_read,
        "records_accepted": records_accepted,
        "records_rejected": records_rejected,
        "started_at": started_at.isoformat(),
        "finished_at": finished_at.isoformat(),
        "duration_seconds": round(
            (finished_at - started_at).total_seconds(),
            3,
        ),
        "error_message": error_message,
    }

    # Add incremental metadata only when explicitly supplied.
    # This preserves the legacy JSONL record structure for old callers.
    optional_metadata = {
        "batch_id": batch_id,
        "source_version": source_version,
        "run_mode": run_mode,
        "watermark_before": watermark_before,
        "watermark_after": watermark_after,
    }

    for name, value in optional_metadata.items():
        if value is not None:
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be a non-empty string.")
            audit_record[name] = value

    allowed_run_modes = {
        "full_snapshot",
        "snapshot_compare",
        "file_delta",
        "retry",
    }

    if run_mode is not None and run_mode not in allowed_run_modes:
        raise ValueError(f"Unsupported run mode: {run_mode}")

    incremental_counts = {
        "records_new": records_new,
        "records_changed": records_changed,
        "records_unchanged": records_unchanged,
        "records_loaded": records_loaded,
    }

    for name, value in incremental_counts.items():
        if value is None:
            continue

        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(f"{name} must be an integer.")

        if value < 0:
            raise ValueError(f"{name} cannot be negative.")

        audit_record[name] = value

    AUDIT_DIR.mkdir(parents=True, exist_ok=True)

    with AUDIT_FILE.open("a", encoding="utf-8") as file:
        file.write(
            json.dumps(audit_record, ensure_ascii=False) + "\n"
        )

    logger.info(
        "ETL audit recorded: source=%s status=%s read=%s accepted=%s rejected=%s",
        source,
        status,
        records_read,
        records_accepted,
        records_rejected,
    )

    return audit_record


def read_audit_records() -> list[dict]:
    """Read all previously recorded ETL executions."""

    if not AUDIT_FILE.exists():
        return []

    records = []

    with AUDIT_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                records.append(json.loads(line))

    return records


if __name__ == "__main__":
    record = record_etl_run(
        source="fda",
        source_file="drug-ndc-0001-of-0001.json.zip",
        status="success",
        records_read=100,
        records_accepted=98,
        records_rejected=2,
    )

    print("Audit test successful:")
    print(json.dumps(record, indent=4, ensure_ascii=False))

    print(f"\nTotal audit records: {len(read_audit_records())}")
