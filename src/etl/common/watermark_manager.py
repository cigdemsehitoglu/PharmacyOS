"""PharmacyOS incremental ETL watermark management."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from typing import Callable, Optional


VALID_SOURCES = {
    "fda",
    "dailymed",
    "nppes",
    "rxnorm",
    "rxclass",
}


ProgressionStrategy = Callable[[str, str], bool]


@dataclass
class Watermark:
    """Represent the latest successfully processed source position."""

    source_name: str
    watermark_type: str
    watermark_value: str
    source_version: Optional[str] = None
    updated_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    last_successful_batch_id: Optional[str] = None


class WatermarkManager:
    """Manage validated in-memory ETL watermarks."""

    def __init__(
        self,
        batch_manager=None,
        progression_strategies=None,
    ):
        self._batch_manager = batch_manager
        self._watermarks = {}
        self._progression_strategies = {}

        for key, strategy in (progression_strategies or {}).items():
            if not isinstance(key, tuple) or len(key) != 2:
                raise ValueError(
                    "Progression strategy keys must be "
                    "(source_name, watermark_type) tuples."
                )

            source_name, watermark_type = key

            normalized_source = str(source_name).strip().lower()
            normalized_type = str(watermark_type).strip()

            if normalized_source not in VALID_SOURCES:
                raise ValueError(
                    f"Unsupported strategy source: {source_name}"
                )

            if not normalized_type:
                raise ValueError(
                    "Strategy watermark type cannot be empty."
                )

            if not callable(strategy):
                raise TypeError(
                    "Progression strategies must be callable."
                )

            self._progression_strategies[
                (normalized_source, normalized_type)
            ] = strategy

    def _validate_batch(
        self,
        source_name: str,
        batch_id: Optional[str],
    ):
        """Verify the actual batch record before watermark advancement."""

        if not batch_id or not str(batch_id).strip():
            raise ValueError(
                "A valid batch_id is required to advance a watermark."
            )

        if self._batch_manager is None:
            raise ValueError(
                "A BatchManager instance is required for "
                "watermark validation."
            )

        try:
            batch = self._batch_manager.get_batch(str(batch_id).strip())
        except KeyError:
            raise ValueError(
                f"ETL batch not found: {batch_id}"
            ) from None

        batch_source = str(batch.source_name).strip().lower()

        if batch_source != source_name:
            raise ValueError(
                "Batch source does not match watermark source."
            )

        batch_status = getattr(batch.status, "value", batch.status)
        batch_status = str(batch_status).strip().lower()

        if batch_status != "success":
            raise ValueError(
                "A watermark can only advance after "
                "the associated batch succeeds."
            )

        return batch

    def _validate_progression(
        self,
        source_name: str,
        watermark_type: str,
        new_value: str,
        previous_value: str,
    ):
        """Prevent watermark regression using an explicit strategy."""

        strategy_key = (source_name, watermark_type)
        strategy = self._progression_strategies.get(strategy_key)

        if strategy is not None:
            result = strategy(new_value, previous_value)

            if not isinstance(result, bool):
                raise TypeError(
                    "Progression strategy must return a boolean."
                )

            if not result:
                raise ValueError(
                    "Watermark progression was rejected by "
                    "the configured strategy."
                )

            return

        try:
            new_number = Decimal(new_value)
            previous_number = Decimal(previous_value)
        except InvalidOperation:
            raise ValueError(
                "A progression strategy is required for "
                f"non-numeric watermark type: {watermark_type}"
            ) from None

        if not new_number.is_finite() or not previous_number.is_finite():
            raise ValueError(
                "Numeric watermarks must contain finite values."
            )

        if new_number < previous_number:
            raise ValueError(
                "Watermark regression is not allowed."
            )

    def advance_watermark(
        self,
        source_name: str,
        watermark_type: str,
        watermark_value: str,
        batch_id: Optional[str] = None,
        batch_status: Optional[str] = None,
        source_version: Optional[str] = None,
    ) -> Watermark:
        """Advance a watermark after validating its successful batch."""

        if not isinstance(source_name, str) or not source_name.strip():
            raise ValueError("source_name cannot be empty.")

        normalized_source = source_name.strip().lower()

        if normalized_source not in VALID_SOURCES:
            raise ValueError(
                f"Unsupported ETL source: {source_name}"
            )

        if not isinstance(watermark_type, str) or not watermark_type.strip():
            raise ValueError("watermark_type cannot be empty.")

        normalized_type = watermark_type.strip()

        if watermark_value is None or not str(watermark_value).strip():
            raise ValueError("watermark_value cannot be empty.")

        normalized_value = str(watermark_value).strip()

        # Retain compatibility with callers that explicitly pass status,
        # but never trust it instead of the actual batch record.
        if batch_status is not None:
            supplied_status = getattr(
                batch_status, "value", batch_status
            )
            if str(supplied_status).strip().lower() != "success":
                raise ValueError(
                    "A watermark cannot advance for an unsuccessful batch."
                )

        batch = self._validate_batch(
            normalized_source,
            batch_id,
        )

        key = (normalized_source, normalized_type)
        current = self._watermarks.get(key)

        if current is not None:
            self._validate_progression(
                normalized_source,
                normalized_type,
                normalized_value,
                current.watermark_value,
            )

        watermark = Watermark(
            source_name=normalized_source,
            watermark_type=normalized_type,
            watermark_value=normalized_value,
            source_version=source_version,
            updated_at=datetime.now(timezone.utc),
            last_successful_batch_id=batch.batch_id,
        )

        self._watermarks[key] = watermark

        return watermark

    def get_watermark(
        self,
        source_name: str,
        watermark_type: Optional[str] = None,
    ) -> Optional[Watermark]:
        """Return a watermark by source and optional watermark type."""

        normalized_source = source_name.strip().lower()

        if watermark_type is not None:
            key = (normalized_source, watermark_type.strip())
            return self._watermarks.get(key)

        matching_watermarks = [
            watermark
            for watermark in self._watermarks.values()
            if watermark.source_name == normalized_source
        ]

        if not matching_watermarks:
            return None

        return max(
            matching_watermarks,
            key=lambda watermark: watermark.updated_at,
        )

    def get(
        self,
        source_name: str,
        watermark_type: Optional[str] = None,
    ):
        """Alias for get_watermark."""

        return self.get_watermark(source_name, watermark_type)

    def list_watermarks(self):
        """Return all stored watermarks."""

        return list(self._watermarks.values())

    def list(self):
        """Alias for list_watermarks."""

        return self.list_watermarks()
