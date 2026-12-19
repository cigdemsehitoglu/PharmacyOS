import ast
from pathlib import Path


DAG_PATH = (
    Path(__file__).resolve().parents[1]
    / "dags"
    / "pharmacyos_pipeline_dag.py"
)


def load_dag():
    source = DAG_PATH.read_text(encoding="utf-8")
    return source, ast.parse(source)


def get_top_level_assignments(tree):
    assignments = {}

    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    assignments[target.id] = node.value

    return assignments


def get_default_args(tree):
    for node in tree.body:
        if isinstance(node, ast.Assign):
            if any(
                isinstance(target, ast.Name)
                and target.id == "DEFAULT_ARGS"
                for target in node.targets
            ):
                return node.value

    raise AssertionError("DEFAULT_ARGS was not found.")


def test_active_dag_identity_and_configuration():
    _, tree = load_dag()
    assignments = get_top_level_assignments(tree)

    dag_calls = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and ast.unparse(node.func) == "DAG"
    ]

    assert len(dag_calls) == 1

    keywords = {
        keyword.arg: keyword.value
        for keyword in dag_calls[0].keywords
    }

    dag_id_node = keywords["dag_id"]
    dag_id = (
        ast.literal_eval(assignments[dag_id_node.id])
        if isinstance(dag_id_node, ast.Name)
        else ast.literal_eval(dag_id_node)
    )

    assert dag_id == "pharmacyos_quality_and_dbt_pipeline"
    assert ast.literal_eval(keywords["schedule"]) is None
    assert ast.literal_eval(keywords["catchup"]) is False
    assert ast.literal_eval(keywords["max_active_runs"]) == 1


def test_active_dag_has_all_expected_tasks():
    _, tree = load_dag()

    expected_tasks = {
        "runtime_preflight",
        "soda_source_quality",
        "gx_source_quality",
        "dbt_staging_build_and_test",
        "dbt_intermediate_build_and_test",
        "gx_intermediate_batch_quality",
        "dbt_core_build_and_test",
        "dbt_marts_build_and_test",
    }

    actual_tasks = {
        keyword.value.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and ast.unparse(node.func).endswith("Operator")
        for keyword in node.keywords
        if keyword.arg == "task_id"
        and isinstance(keyword.value, ast.Constant)
        and isinstance(keyword.value.value, str)
    }

    assert expected_tasks.issubset(actual_tasks)

    python_operator_imported = any(
        isinstance(node, ast.ImportFrom)
        and node.module == "airflow.providers.standard.operators.python"
        and any(alias.name == "PythonOperator" for alias in node.names)
        for node in ast.walk(tree)
    )

    assert python_operator_imported


def test_pipeline_dependency_order():
    _, tree = load_dag()

    expressions = {
        ast.unparse(node)
        for node in ast.walk(tree)
        if isinstance(node, ast.BinOp)
        and isinstance(node.op, ast.RShift)
    }

    expected = {
        "runtime_preflight_task >> [soda_source_quality, gx_source_quality]",
        "[soda_source_quality, gx_source_quality] >> dbt_staging",
        "dbt_staging >> dbt_intermediate",
        "dbt_intermediate >> gx_batch_quality",
        "gx_batch_quality >> dbt_core",
        "dbt_core >> dbt_marts",
    }

    assert expected.issubset(expressions)


def test_external_command_execution_protections():
    _, tree = load_dag()

    calls = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and ast.unparse(node.func) == "subprocess.run"
    ]

    assert len(calls) == 1

    keywords = {
        keyword.arg: keyword.value
        for keyword in calls[0].keywords
    }

    assert ast.literal_eval(keywords["shell"]) is False
    assert ast.literal_eval(keywords["check"]) is True
    assert ast.unparse(keywords["timeout"]) == "COMMAND_TIMEOUT_SECONDS"
    assert ast.unparse(keywords["cwd"]) == "str(root)"

    assignments = get_top_level_assignments(tree)

    assert ast.literal_eval(
        assignments["COMMAND_TIMEOUT_SECONDS"]
    ) == 7200

    timeout_handler_found = any(
        isinstance(node, ast.ExceptHandler)
        and isinstance(node.type, ast.Attribute)
        and node.type.attr == "TimeoutExpired"
        for node in ast.walk(tree)
    )

    assert timeout_handler_found

    default_args = get_default_args(tree)
    timeout_value = None

    for key, value in zip(default_args.keys, default_args.values):
        if isinstance(key, ast.Constant) and key.value == "execution_timeout":
            timeout_value = ast.unparse(value)

    assert timeout_value == "timedelta(hours=2, minutes=15)"


def test_external_command_environment_variables():
    source, _ = load_dag()

    expected = {
        "PHARMACYOS_SODA_CONTRACTS_COMMAND",
        "PHARMACYOS_GX_SOURCE_COMMAND",
        "PHARMACYOS_DBT_STAGING_COMMAND",
        "PHARMACYOS_DBT_INTERMEDIATE_COMMAND",
        "PHARMACYOS_GX_BATCH_COMMAND",
        "PHARMACYOS_DBT_CORE_COMMAND",
        "PHARMACYOS_DBT_MARTS_COMMAND",
    }

    for variable in expected:
        assert variable in source


def test_dag_has_no_direct_database_credentials_or_connections():
    source, _ = load_dag()
    lowered = source.lower()

    assert "create_engine(" not in lowered
    assert "psycopg.connect(" not in lowered
    assert "db_password" not in lowered
