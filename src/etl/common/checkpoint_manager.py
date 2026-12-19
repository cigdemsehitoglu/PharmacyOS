"""PharmacyOS incremental ETL checkpoint management."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Optional


VALID_SOURCES = {
    "fda",
    "dailymed",
    "nppes",
    "rxnorm",
    "rxclass",
}

VALID_STATUSES = {
    "completed",
    "failed",
    "running",
}


@dataclass
class ETLCheckpoint:
    """Represent an ETL processing checkpoint."""

    batch_id: str
    source_name: str
    checkpoint_key: str
    checkpoint_value: str
    status: str = "completed"
    updated_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class CheckpointManager:
    """Manage in-memory ETL checkpoints."""

    def __init__(self):
        self._checkpoints: dict[tuple[str, str], ETLCheckpoint] = {}

    def save_checkpoint(
        self,
        batch_id: str,
        source_name: str,
        checkpoint_key: str,
        checkpoint_value: str,
        status: str = "completed",
    ) -> ETLCheckpoint:
        """Save or update a checkpoint for a batch."""

        normalized_source = source_name.strip().lower()
        normalized_status = str(status).strip().lower()

        if normalized_source not in VALID_SOURCES:
            raise ValueError(
                f"Unsupported ETL source: {source_name}"
            )

        if not batch_id or not batch_id.strip():
            raise ValueError("batch_id cannot be empty.")

        if not checkpoint_key or not checkpoint_key.strip():
            raise ValueError("checkpoint_key cannot be empty.")

        if checkpoint_value is None:
            raise ValueError("checkpoint_value cannot be None.")

        if normalized_status not in VALID_STATUSES:
            raise ValueError(
                f"Unsupported checkpoint status: {status}"
            )

        checkpoint = ETLCheckpoint(
            batch_id=batch_id.strip(),
            source_name=normalized_source,
            checkpoint_key=checkpoint_key.strip(),
            checkpoint_value=str(checkpoint_value),
            status=normalized_status,
            updated_at=datetime.now(timezone.utc),
        )

        checkpoint_id = (
            checkpoint.batch_id,
            checkpoint.checkpoint_key,
        )
        self._checkpoints[checkpoint_id] = checkpoint
        return checkpoint

    def get_checkpoint(
        self,
        batch_id: str,
        checkpoint_key: Optional[str] = None,
    ) -> Optional[ETLCheckpoint]:
        """Retrieve a checkpoint, optionally by its key."""

        normalized_batch_id = batch_id.strip()

        if checkpoint_key is not None:
            normalized_key = checkpoint_key.strip()
            return self._checkpoints.get(
                (normalized_batch_id, normalized_key)
            )

        matching = self.get_checkpoints(normalized_batch_id)

        if len(matching) > 1:
            raise ValueError(
                "Multiple checkpoints exist for this batch. "
                "Specify checkpoint_key."
            )

        return matching[0] if matching else None

    def get_checkpoints(
        self,
        batch_id: str,
    ) -> list[ETLCheckpoint]:
        """Retrieve all checkpoints belonging to a batch."""

        normalized_batch_id = batch_id.strip()

        matching = [
            checkpoint
            for (stored_batch_id, _), checkpoint
            in self._checkpoints.items()
            if stored_batch_id == normalized_batch_id
        ]

        return sorted(
            matching,
            key=lambda checkpoint: checkpoint.checkpoint_key,
        )

    def get_last_completed_checkpoint(
        self,
        source_name: str,
    ) -> Optional[ETLCheckpoint]:
        """Return the latest completed checkpoint for a source."""

        normalized_source = source_name.strip().lower()

        if normalized_source not in VALID_SOURCES:
            raise ValueError(
                f"Unsupported ETL source: {source_name}"
            )

        completed = [
            checkpoint
            for checkpoint in self._checkpoints.values()
            if checkpoint.source_name == normalized_source
            and checkpoint.status == "completed"
        ]

        if not completed:
            return None

        return max(
            completed,
            key=lambda checkpoint: checkpoint.updated_at,
        )

    def list_checkpoints(self):
        """Return all stored checkpoints."""

        return list(self._checkpoints.values())
