import sys
import unittest

from pathlib import Path

AIRFLOW_ROOT = Path(__file__).resolve().parents[1]

SCRIPTS_DIR = AIRFLOW_ROOT / "scripts"

sys.path.insert(
    0,
    str(SCRIPTS_DIR),
)

import run_soda_contracts as runner


class TestSodaContractRunner(unittest.TestCase):

    def test_zero_exit_code_is_pass(self):
        self.assertEqual(
            runner.classify_exit_code(0),
            "PASS",
        )

    def test_nonzero_exit_code_is_non_pass(self):
        for code in [1, 2, 3, 4, 127]:
            with self.subTest(code=code):
                self.assertEqual(
                    runner.classify_exit_code(code),
                    "NONZERO_EXIT",
                )

    def test_bytes_decode_with_replacement(self):
        result = runner.decode_output(
            b"valid text \x9e"
        )

        self.assertIn(
            "valid text",
            result,
        )

        self.assertIsInstance(
            result,
            str,
        )

    def test_none_output_is_empty_string(self):
        self.assertEqual(
            runner.decode_output(None),
            "",
        )

    def test_command_argument_order(self):
        command = runner.build_command(
            "soda",
            "data_source.yml",
            "contract.yml",
        )

        self.assertEqual(
            command,
            [
                "soda",
                "contract",
                "verify",
                "-ds",
                "data_source.yml",
                "-c",
                "contract.yml",
            ],
        )

    def test_database_password_is_redacted(self):
        original = runner.os.environ.get(
            "DB_PASSWORD"
        )

        try:
            runner.os.environ["DB_PASSWORD"] = (
                "test-secret-value"
            )

            result = runner.redact_text(
                "Connection failed: test-secret-value"
            )

            self.assertNotIn(
                "test-secret-value",
                result,
            )

            self.assertIn(
                "***REDACTED***",
                result,
            )

        finally:
            if original is None:
                runner.os.environ.pop(
                    "DB_PASSWORD",
                    None,
                )
            else:
                runner.os.environ["DB_PASSWORD"] = original


if __name__ == "__main__":
    unittest.main(verbosity=2)
