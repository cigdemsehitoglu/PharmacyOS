import ast
import unittest
from pathlib import Path


AIRFLOW_ROOT = next(
    (
        parent
        for parent in Path(__file__).resolve().parents
        if (
            parent
            / "dags"
            / "pharmacyos_pipeline_dag.py"
        ).is_file()
    ),
    None,
)

if AIRFLOW_ROOT is None:
    raise FileNotFoundError(
        "Could not locate the PharmacyOS Airflow DAG directory."
    )

DAG_FILE = (
    AIRFLOW_ROOT
    / "dags"
    / "pharmacyos_pipeline_dag.py"
)


class TestPharmacyOSAirflowDag(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.source = DAG_FILE.read_text(
            encoding="utf-8"
        )
        cls.tree = ast.parse(cls.source)

    def test_dag_python_syntax(self):
        compile(
            self.source,
            str(DAG_FILE),
            "exec",
        )

    def test_expected_dag_id(self):
        self.assertIn(
            'DAG_ID = "pharmacyos_quality_and_dbt_pipeline"',
            self.source,
        )

    def test_manual_trigger_is_configured(self):
        self.assertIn(
            "schedule=None",
            self.source,
        )

    def test_catchup_is_disabled(self):
        self.assertIn(
            "catchup=False",
            self.source,
        )

    def test_single_active_run(self):
        self.assertIn(
            "max_active_runs=1",
            self.source,
        )

    def test_retry_policy(self):
        self.assertIn(
            '"retries": 2',
            self.source,
        )
        self.assertIn(
            "retry_exponential_backoff",
            self.source,
        )
        self.assertIn(
            "max_retry_delay",
            self.source,
        )

    def test_failure_callback_exists(self):
        self.assertIn(
            "def notify_failure(context):",
            self.source,
        )

    def test_required_task_ids(self):
        expected_ids = [
            "runtime_preflight",
            "soda_source_quality",
            "gx_source_quality",
            "dbt_staging_build_and_test",
            "dbt_intermediate_build_and_test",
            "gx_intermediate_batch_quality",
            "dbt_core_build_and_test",
            "dbt_marts_build_and_test",
        ]

        for task_id in expected_ids:
            with self.subTest(task_id=task_id):
                self.assertIn(
                    f'task_id="{task_id}"',
                    self.source,
                )

    def test_shell_execution_is_disabled(self):
        self.assertIn(
            "shell=False",
            self.source,
        )

    def test_all_external_commands_are_configurable(self):
        expected_variables = [
            "PHARMACYOS_SODA_CONTRACTS_COMMAND",
            "PHARMACYOS_GX_SOURCE_COMMAND",
            "PHARMACYOS_DBT_STAGING_COMMAND",
            "PHARMACYOS_DBT_INTERMEDIATE_COMMAND",
            "PHARMACYOS_GX_BATCH_COMMAND",
            "PHARMACYOS_DBT_CORE_COMMAND",
            "PHARMACYOS_DBT_MARTS_COMMAND",
        ]

        for variable in expected_variables:
            with self.subTest(variable=variable):
                self.assertIn(
                    variable,
                    self.source,
                )

    def test_task_dependency_sequence(self):
        expected_dependencies = [
            "runtime_preflight_task >> [",
            "] >> dbt_staging",
            "dbt_staging >> dbt_intermediate",
            "dbt_intermediate >> gx_batch_quality",
            "gx_batch_quality >> dbt_core",
            "dbt_core >> dbt_marts",
        ]

        for dependency in expected_dependencies:
            with self.subTest(dependency=dependency):
                self.assertIn(
                    dependency,
                    self.source,
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
