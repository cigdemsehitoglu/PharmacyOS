
"""
PharmacyOS Change Detector.

Detects new, changed, and unchanged records
using deterministic SHA-256 content hashes.
"""

import hashlib
import json
from typing import Any


class ChangeDetector:
    """Compare source records using stable content hashes."""

    def calculate_hash(self, record: dict[str, Any]) -> str:
        if not isinstance(record, dict):
            raise TypeError("Record must be a dictionary.")

        serialized = json.dumps(
            record,
            sort_keys=True,
            ensure_ascii=False,
            separators=(",", ":"),
            default=str,
        )

        return hashlib.sha256(
            serialized.encode("utf-8")
        ).hexdigest()

    def detect_change(
        self,
        record: dict[str, Any],
        previous_hash: str | None,
    ) -> str:
        current_hash = self.calculate_hash(record)

        if previous_hash is None:
            return "new"

        if current_hash != previous_hash:
            return "changed"

        return "unchanged"

    def compare_records(
        self,
        records: list[dict[str, Any]],
        previous_hashes: dict[str, str],
        key_field: str,
    ) -> dict[str, list[dict[str, Any]]]:
        if not isinstance(key_field, str) or not key_field.strip():
            raise ValueError("Key field cannot be empty.")

        results = {
            "new": [],
            "changed": [],
            "unchanged": [],
        }

        seen_keys = set()

        for record in records:
            if not isinstance(record, dict):
                raise TypeError("Each record must be a dictionary.")

            if key_field not in record:
                raise ValueError(
                    f"Missing record key: {key_field}"
                )

            raw_key = record[key_field]

            if raw_key is None:
                raise ValueError("Record key cannot be None.")

            record_key = str(raw_key).strip()

            if not record_key:
                raise ValueError("Record key cannot be empty.")

            if record_key in seen_keys:
                raise ValueError(
                    f"Duplicate record key detected: {record_key}"
                )

            seen_keys.add(record_key)

            previous_hash = previous_hashes.get(record_key)

            change_type = self.detect_change(
                record,
                previous_hash,
            )

            results[change_type].append(record)

        return results


if __name__ == "__main__":
    detector = ChangeDetector()

    previous_hashes = {
        "NDC001": detector.calculate_hash(
            {"ndc": "NDC001", "name": "Product A"}
        )
    }

    records = [
        {"ndc": "NDC001", "name": "Product A"},
        {"ndc": "NDC001", "name": "Product A Updated"},
        {"ndc": "NDC002", "name": "Product B"},
    ]

    results = detector.compare_records(
        records=records,
        previous_hashes=previous_hashes,
        key_field="ndc",
    )

    print("CHANGE DETECTOR TEST")
    print(f"NEW: {len(results['new'])}")
    print(f"CHANGED: {len(results['changed'])}")
    print(f"UNCHANGED: {len(results['unchanged'])}")
