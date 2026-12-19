
"""
PharmacyOS ETL Batch Manager.

Provides unique batch identification and in-memory execution
state management. Database persistence will be implemented
in a later, separately reviewed stage.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4


class BatchStatus(str, Enum):
    RUNNING = "running"
    SUCCESS = "success"
    FAILED = "failed"
    PARTIAL = "partial"


@dataclass
class ETLBatch:
    batch_id: str
    source_name: str
    source_version: str | None
    source_file: str | None
    status: BatchStatus
    started_at: datetime
    completed_at: datetime | None = None
    records_read: int = 0
    records_inserted: int = 0
    records_updated: int = 0
    records_rejected: int = 0
    error_message: str | None = None


class BatchManager:
    """Manage ETL batch lifecycle in memory."""

    ALLOWED_SOURCES = {"fda", "dailymed", "nppes"}

    def __init__(self):
        self._batches: dict[str, ETLBatch] = {}

    def start_batch(
        self,
        source_name: str,
        source_version: str | None = None,
        source_file: str | None = None,
    ) -> ETLBatch:
        source_name = source_name.strip().lower()

        if source_name not in self.ALLOWED_SOURCES:
            raise ValueError(
                f"Unsupported ETL source: {source_name}"
            )

        running_batch = next(
            (
                existing_batch
                for existing_batch in self._batches.values()
                if existing_batch.source_name == source_name
                and existing_batch.status == BatchStatus.RUNNING
            ),
            None,
        )

        if running_batch is not None:
            raise ValueError(
                f"A running batch already exists for source: {source_name}"
            )

        batch = ETLBatch(
            batch_id=str(uuid4()),
            source_name=source_name,
            source_version=source_version,
            source_file=source_file,
            status=BatchStatus.RUNNING,
            started_at=datetime.now(timezone.utc),
        )

        self._batches[batch.batch_id] = batch

        return batch

    def update_counts(
        self,
        batch_id: str,
        records_read: int = 0,
        records_inserted: int = 0,
        records_updated: int = 0,
        records_rejected: int = 0,
    ) -> ETLBatch:
        batch = self._get_batch(batch_id)

        if batch.status != BatchStatus.RUNNING:
            raise ValueError(
                "Counts can only be updated for running batches."
            )

        counts = {
            "records_read": records_read,
            "records_inserted": records_inserted,
            "records_updated": records_updated,
            "records_rejected": records_rejected,
        }

        for name, value in counts.items():
            if not isinstance(value, int) or isinstance(value, bool):
                raise TypeError(f"{name} must be an integer.")

            if value < 0:
                raise ValueError(f"{name} cannot be negative.")

        for name, value in counts.items():
            setattr(
                batch,
                name,
                getattr(batch, name) + value
            )

        return batch

    def finish_batch(
        self,
        batch_id: str,
        status: BatchStatus,
        error_message: str | None = None,
    ) -> ETLBatch:
        batch = self._get_batch(batch_id)

        if batch.status != BatchStatus.RUNNING:
            raise ValueError(
                "Only running batches can be completed."
            )

        if status not in {
            BatchStatus.SUCCESS,
            BatchStatus.FAILED,
            BatchStatus.PARTIAL,
        }:
            raise ValueError("Invalid terminal batch status.")

        if status == BatchStatus.FAILED and not error_message:
            raise ValueError(
                "A failed batch requires an error message."
            )

        batch.status = status
        batch.error_message = error_message
        batch.completed_at = datetime.now(timezone.utc)

        return batch

    def get_batch(self, batch_id: str) -> ETLBatch:
        return self._get_batch(batch_id)

    def list_batches(self) -> list[ETLBatch]:
        return list(self._batches.values())

    def _get_batch(self, batch_id: str) -> ETLBatch:
        try:
            return self._batches[batch_id]
        except KeyError:
            raise KeyError(
                f"ETL batch not found: {batch_id}"
            ) from None


if __name__ == "__main__":
    manager = BatchManager()

    batch = manager.start_batch(
        source_name="fda",
        source_version="test-release",
        source_file="test-source.json",
    )

    manager.update_counts(
        batch.batch_id,
        records_read=100,
        records_inserted=80,
        records_updated=15,
        records_rejected=5,
    )

    completed = manager.finish_batch(
        batch.batch_id,
        BatchStatus.SUCCESS,
    )

    print("BATCH MANAGER TEST")
    print(f"BATCH ID: {completed.batch_id}")
    print(f"SOURCE: {completed.source_name}")
    print(f"STATUS: {completed.status.value}")
    print(f"RECORDS READ: {completed.records_read}")
    print(f"RECORDS INSERTED: {completed.records_inserted}")
    print(f"RECORDS UPDATED: {completed.records_updated}")
    print(f"RECORDS REJECTED: {completed.records_rejected}")
