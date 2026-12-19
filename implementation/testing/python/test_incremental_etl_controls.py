"""Unit tests for PharmacyOS incremental ETL control modules."""

import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[3]
COMMON_DIR = PROJECT_ROOT / "src" / "etl" / "common"

sys.path.insert(0, str(COMMON_DIR))

from batch_manager import BatchManager, BatchStatus
from watermark_manager import WatermarkManager
from change_detector import ChangeDetector
from checkpoint_manager import CheckpointManager


def test_batch_creation():
    manager = BatchManager()
    batch = manager.start_batch("fda")

    assert batch.source_name == "fda"
    assert batch.status == BatchStatus.RUNNING
    assert batch.batch_id


def test_batch_ids_are_unique():
    manager = BatchManager()

    first = manager.start_batch("fda")
    second = manager.start_batch("nppes")

    assert first.batch_id != second.batch_id


def test_batch_count_updates():
    manager = BatchManager()
    batch = manager.start_batch("fda")

    manager.update_counts(
        batch.batch_id,
        records_read=100,
        records_inserted=70,
        records_updated=25,
        records_rejected=5,
    )

    assert batch.records_read == 100
    assert batch.records_inserted == 70
    assert batch.records_updated == 25
    assert batch.records_rejected == 5


def test_batch_success_completion():
    manager = BatchManager()
    batch = manager.start_batch("dailymed")

    result = manager.finish_batch(
        batch.batch_id,
        BatchStatus.SUCCESS,
    )

    assert result.status == BatchStatus.SUCCESS
    assert result.completed_at is not None


def test_failed_batch_requires_error_message():
    manager = BatchManager()
    batch = manager.start_batch("nppes")

    with pytest.raises(ValueError):
        manager.finish_batch(
            batch.batch_id,
            BatchStatus.FAILED,
        )


def test_watermark_creation():
    batch_manager = BatchManager()
    batch = batch_manager.start_batch("fda")
    batch_manager.finish_batch(batch.batch_id, BatchStatus.SUCCESS)

    manager = WatermarkManager(batch_manager)

    watermark = manager.advance_watermark(
        source_name="fda",
        watermark_type="source_release",
        watermark_value="release-001",
        batch_id=batch.batch_id,
    )

    assert watermark.source_name == "fda"
    assert watermark.watermark_value == "release-001"
    assert watermark.last_successful_batch_id == batch.batch_id




def test_watermark_rejects_unsuccessful_batch():
    batch_manager = BatchManager()
    batch = batch_manager.start_batch("fda")
    batch_manager.finish_batch(
        batch.batch_id,
        BatchStatus.FAILED,
        error_message="Test failure",
    )

    manager = WatermarkManager(batch_manager)

    with pytest.raises(ValueError):
        manager.advance_watermark(
            source_name="fda",
            watermark_type="source_release",
            watermark_value="release-001",
            batch_id=batch.batch_id,
        )

    assert manager.get_watermark("fda") is None




def test_watermark_source_validation():
    manager = WatermarkManager(BatchManager())

    with pytest.raises(ValueError):
        manager.advance_watermark(
            source_name="unknown",
            watermark_type="source_release",
            watermark_value="release-001",
            batch_id="unknown-batch",
        )




def test_hash_is_deterministic():
    detector = ChangeDetector()

    first = detector.calculate_hash(
        {"ndc": "001", "name": "Product A"}
    )

    second = detector.calculate_hash(
        {"name": "Product A", "ndc": "001"}
    )

    assert first == second


def test_change_detection():
    detector = ChangeDetector()

    original = {"ndc": "001", "name": "Product A"}
    original_hash = detector.calculate_hash(original)

    assert detector.detect_change(original, None) == "new"
    assert detector.detect_change(
        original, original_hash
    ) == "unchanged"

    changed = {"ndc": "001", "name": "Product B"}

    assert detector.detect_change(
        changed, original_hash
    ) == "changed"


def test_record_comparison():
    detector = ChangeDetector()

    original = {"ndc": "001", "name": "Product A"}
    previous_product = {"ndc": "003", "name": "Product B"}

    previous_hashes = {
        "001": detector.calculate_hash(original),
        "003": detector.calculate_hash(previous_product),
    }

    records = [
        original,
        {"ndc": "003", "name": "Product C"},
        {"ndc": "002", "name": "Product C"},
    ]

    result = detector.compare_records(
        records,
        previous_hashes,
        "ndc",
    )

    assert len(result["new"]) == 1
    assert len(result["changed"]) == 1
    assert len(result["unchanged"]) == 1


def test_checkpoint_creation_and_retrieval():
    manager = CheckpointManager()

    checkpoint = manager.save_checkpoint(
        batch_id="batch-001",
        source_name="fda",
        checkpoint_key="record_position",
        checkpoint_value="1000",
    )

    retrieved = manager.get_checkpoint("batch-001")

    assert retrieved == checkpoint
    assert retrieved.status == "completed"


def test_failed_checkpoint_is_not_last_completed():
    manager = CheckpointManager()

    manager.save_checkpoint(
        batch_id="batch-001",
        source_name="fda",
        checkpoint_key="record_position",
        checkpoint_value="1000",
        status="failed",
    )

    assert manager.get_last_completed_checkpoint("fda") is None


def test_checkpoint_source_validation():
    manager = CheckpointManager()

    with pytest.raises(ValueError):
        manager.save_checkpoint(
            batch_id="batch-001",
            source_name="unknown",
            checkpoint_key="position",
            checkpoint_value="100",
        )


def test_multiple_checkpoints_per_batch():
    manager = CheckpointManager()

    record_checkpoint = manager.save_checkpoint(
        batch_id="batch-multi-001",
        source_name="fda",
        checkpoint_key="record_position",
        checkpoint_value="1000",
    )

    file_checkpoint = manager.save_checkpoint(
        batch_id="batch-multi-001",
        source_name="fda",
        checkpoint_key="file_position",
        checkpoint_value="25",
    )

    checkpoints = manager.get_checkpoints("batch-multi-001")

    assert len(checkpoints) == 2

    assert manager.get_checkpoint(
        "batch-multi-001",
        "record_position",
    ) == record_checkpoint

    assert manager.get_checkpoint(
        "batch-multi-001",
        "file_position",
    ) == file_checkpoint


def test_batch_manager_rejects_second_running_batch_for_same_source():
    manager = BatchManager()

    manager.start_batch("fda")

    with pytest.raises(ValueError):
        manager.start_batch("fda")


def test_batch_manager_allows_new_batch_after_previous_finishes():
    manager = BatchManager()

    first_batch = manager.start_batch("fda")

    manager.finish_batch(
        first_batch.batch_id,
        BatchStatus.SUCCESS,
    )

    second_batch = manager.start_batch("fda")

    assert second_batch.batch_id != first_batch.batch_id
    assert second_batch.status == BatchStatus.RUNNING


@pytest.mark.parametrize("invalid_key", [None, "", "   "])
def test_record_comparison_rejects_empty_keys(invalid_key):
    detector = ChangeDetector()

    with pytest.raises(ValueError):
        detector.compare_records(
            records=[{"ndc": invalid_key, "name": "Product A"}],
            previous_hashes={},
            key_field="ndc",
        )


def test_record_comparison_rejects_duplicate_keys():
    detector = ChangeDetector()

    records = [
        {"ndc": "001", "name": "Product A"},
        {"ndc": "001", "name": "Product B"},
    ]

    with pytest.raises(ValueError):
        detector.compare_records(
            records=records,
            previous_hashes={},
            key_field="ndc",
        )

def _create_completed_batch(batch_manager, source_name="fda"):
    batch = batch_manager.start_batch(source_name)
    batch_manager.finish_batch(batch.batch_id, BatchStatus.SUCCESS)
    return batch


def test_watermark_rejects_unknown_batch():
    batch_manager = BatchManager()
    manager = WatermarkManager(batch_manager)

    with pytest.raises(ValueError):
        manager.advance_watermark(
            source_name="fda",
            watermark_type="source_release",
            watermark_value="release-001",
            batch_id="missing-batch",
        )


def test_watermark_rejects_batch_from_different_source():
    batch_manager = BatchManager()
    batch = _create_completed_batch(batch_manager, "nppes")
    manager = WatermarkManager(batch_manager)

    with pytest.raises(ValueError):
        manager.advance_watermark(
            source_name="fda",
            watermark_type="source_release",
            watermark_value="release-001",
            batch_id=batch.batch_id,
        )


def test_watermark_rejects_numeric_regression():
    batch_manager = BatchManager()
    manager = WatermarkManager(batch_manager)

    first_batch = _create_completed_batch(batch_manager)

    manager.advance_watermark(
        source_name="fda",
        watermark_type="record_position",
        watermark_value="1000",
        batch_id=first_batch.batch_id,
    )

    second_batch = _create_completed_batch(batch_manager)

    with pytest.raises(ValueError):
        manager.advance_watermark(
            source_name="fda",
            watermark_type="record_position",
            watermark_value="900",
            batch_id=second_batch.batch_id,
        )

    current = manager.get_watermark("fda", "record_position")
    assert current.watermark_value == "1000"
    assert current.last_successful_batch_id == first_batch.batch_id


def test_watermark_requires_strategy_for_opaque_releases():
    batch_manager = BatchManager()
    manager = WatermarkManager(batch_manager)

    first_batch = _create_completed_batch(batch_manager)

    manager.advance_watermark(
        source_name="fda",
        watermark_type="source_release",
        watermark_value="release-001",
        batch_id=first_batch.batch_id,
    )

    second_batch = _create_completed_batch(batch_manager)

    with pytest.raises(ValueError):
        manager.advance_watermark(
            source_name="fda",
            watermark_type="source_release",
            watermark_value="release-002",
            batch_id=second_batch.batch_id,
        )


def test_watermark_uses_configured_release_strategy():
    batch_manager = BatchManager()

    def compare_release_versions(new_value, previous_value):
        new_number = int(new_value.rsplit("-", 1)[1])
        previous_number = int(previous_value.rsplit("-", 1)[1])
        return new_number > previous_number

    manager = WatermarkManager(
        batch_manager,
        progression_strategies={
            ("fda", "source_release"): compare_release_versions,
        },
    )

    first_batch = _create_completed_batch(batch_manager)

    manager.advance_watermark(
        source_name="fda",
        watermark_type="source_release",
        watermark_value="release-001",
        batch_id=first_batch.batch_id,
    )

    second_batch = _create_completed_batch(batch_manager)

    updated = manager.advance_watermark(
        source_name="fda",
        watermark_type="source_release",
        watermark_value="release-002",
        batch_id=second_batch.batch_id,
    )

    assert updated.watermark_value == "release-002"
    assert updated.last_successful_batch_id == second_batch.batch_id

def test_audit_preserves_legacy_recording_interface(tmp_path, monkeypatch):
    import importlib

    audit_module = importlib.import_module("src.etl.common.audit")

    audit_dir = tmp_path / "audit"
    audit_file = audit_dir / "etl_runs.jsonl"

    monkeypatch.setattr(audit_module, "AUDIT_DIR", audit_dir)
    monkeypatch.setattr(audit_module, "AUDIT_FILE", audit_file)

    record = audit_module.record_etl_run(
        source="fda",
        source_file="legacy_snapshot.json",
        status="success",
        records_read=10,
        records_accepted=9,
        records_rejected=1,
    )

    stored_records = audit_module.read_audit_records()

    assert len(stored_records) == 1
    assert record["source"] == "fda"
    assert record["source_file"] == "legacy_snapshot.json"
    assert record["status"] == "success"
    assert record["records_read"] == 10
    assert record["records_accepted"] == 9
    assert record["records_rejected"] == 1


def test_audit_supports_incremental_metadata(tmp_path, monkeypatch):
    import importlib

    audit_module = importlib.import_module("src.etl.common.audit")

    audit_dir = tmp_path / "audit"
    audit_file = audit_dir / "etl_runs.jsonl"

    monkeypatch.setattr(audit_module, "AUDIT_DIR", audit_dir)
    monkeypatch.setattr(audit_module, "AUDIT_FILE", audit_file)

    record = audit_module.record_etl_run(
        source="fda",
        source_file="fda_snapshot.json",
        status="success",
        records_read=100,
        records_accepted=5,
        records_rejected=0,
        batch_id="batch-001",
        source_version="release-2026-12",
        run_mode="snapshot_compare",
        watermark_before="release-001",
        watermark_after="release-002",
        records_new=2,
        records_changed=3,
        records_unchanged=95,
        records_loaded=5,
    )

    stored_records = audit_module.read_audit_records()

    assert len(stored_records) == 1
    assert record["batch_id"] == "batch-001"
    assert record["source_version"] == "release-2026-12"
    assert record["run_mode"] == "snapshot_compare"
    assert record["watermark_before"] == "release-001"
    assert record["watermark_after"] == "release-002"
    assert record["records_new"] == 2
    assert record["records_changed"] == 3
    assert record["records_unchanged"] == 95
    assert record["records_loaded"] == 5

    assert stored_records[0] == record
