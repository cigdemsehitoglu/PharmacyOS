import sys
import unittest

from pathlib import Path


AIRFLOW_ROOT = Path(__file__).resolve().parents[1]

SCRIPTS_DIR = AIRFLOW_ROOT / "scripts"

sys.path.insert(
    0,
    str(SCRIPTS_DIR),
)

import run_gx_source_quality as source_runner
import run_gx_batch_checkpoints as batch_runner


class TestGXSourceRunner(unittest.TestCase):

    def test_review_is_preserved(self):
        result = source_runner.classify_source_statuses(
            ["PASS", "PASS", "REVIEW"]
        )

        self.assertEqual(
            result["status"],
            "PASS_WITH_REVIEW",
        )

        self.assertEqual(
            result["review_count"],
            1,
        )

        self.assertEqual(
            result["fail_count"],
            0,
        )

    def test_fail_blocks_source_runner(self):
        result = source_runner.classify_source_statuses(
            ["PASS", "FAIL"]
        )

        self.assertEqual(
            result["status"],
            "FAIL",
        )

    def test_unexpected_status_blocks_source_runner(self):
        result = source_runner.classify_source_statuses(
            ["PASS", "UNKNOWN"]
        )

        self.assertEqual(
            result["status"],
            "FAIL",
        )

    def test_source_group_mapping(self):
        import pandas as pd

        rows = []

        for config in source_runner.SOURCE_CHECKPOINTS.values():
            for check in config["checks"]:
                rows.append({
                    "check_name": check,
                    "check_status": "PASS",
                })

        groups = source_runner.resolve_source_groups(
            pd.DataFrame(rows)
        )

        self.assertEqual(
            set(groups.keys()),
            {
                "FDA",
                "DAILYMED",
                "NPPES",
                "RXCLASS",
                "RXNORM",
            },
        )

        self.assertEqual(
            sum(len(frame) for frame in groups.values()),
            11,
        )

        for group_name, group_dataframe in groups.items():
            self.assertIn(
                "source",
                group_dataframe.columns,
            )

            self.assertEqual(
                set(group_dataframe["source"]),
                {group_name},
            )

    def test_unknown_check_is_rejected(self):
        import pandas as pd

        dataframe = pd.DataFrame([
            {
                "check_name": "UNKNOWN_CHECK",
                "check_status": "PASS",
            }
        ])

        with self.assertRaises(RuntimeError):
            source_runner.resolve_source_groups(
                dataframe
            )

    def test_source_command_arguments(self):
        command = source_runner.build_source_command(
            "python",
            "source.py",
        )

        self.assertEqual(
            command,
            ["python", "source.py"],
        )


class TestGXBatchRunner(unittest.TestCase):

    def test_valid_three_checkpoint_report(self):
        report = {
            "overall_status": "PASS",
            "checkpoint_count": 3,
            "passed_count": 3,
            "non_pass_count": 0,
            "read_only_verified": True,
            "runs": [
                {
                    "model": name,
                    "success": True,
                    "status": "PASS",
                }
                for name in [
                    "RXNORM",
                    "DAILYMED",
                    "RXCLASS",
                ]
            ],
        }

        batch_runner.validate_batch_report(
            report
        )

    def test_batch_failure_is_rejected(self):
        report = {
            "overall_status": "FAIL",
            "checkpoint_count": 3,
            "passed_count": 2,
            "non_pass_count": 1,
            "read_only_verified": True,
            "runs": [],
        }

        with self.assertRaises(RuntimeError):
            batch_runner.validate_batch_report(
                report
            )

    def test_missing_readonly_evidence_is_rejected(self):
        report = {
            "overall_status": "PASS",
            "checkpoint_count": 3,
            "passed_count": 3,
            "non_pass_count": 0,
            "read_only_verified": False,
            "runs": [
                {
                    "model": name,
                    "success": True,
                    "status": "PASS",
                }
                for name in [
                    "RXNORM",
                    "DAILYMED",
                    "RXCLASS",
                ]
            ],
        }

        with self.assertRaises(RuntimeError):
            batch_runner.validate_batch_report(
                report
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
