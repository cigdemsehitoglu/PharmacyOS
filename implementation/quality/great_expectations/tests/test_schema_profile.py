import ast
from pathlib import Path


GX_COMPONENT_DIR = Path(__file__).resolve().parents[1]
PROFILE_PATH = GX_COMPONENT_DIR / "runtime" / "profile_source_schema.py"


def read_profile_source():
    return PROFILE_PATH.read_text(encoding="utf-8")


def extract_query_constants(source):
    tree = ast.parse(source)
    queries = {}

    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue

        for target in node.targets:
            if not isinstance(target, ast.Name):
                continue

            if target.id not in {"columns_query", "tables_query"}:
                continue

            value = node.value

            if (
                isinstance(value, ast.Call)
                and value.args
                and isinstance(value.args[0], ast.Constant)
            ):
                queries[target.id] = value.args[0].value

    return queries


def test_schema_profile_script_has_valid_python_syntax():
    ast.parse(read_profile_source())


def test_schema_profile_defines_information_schema_queries():
    queries = extract_query_constants(read_profile_source())

    assert "columns_query" in queries
    assert "tables_query" in queries

    assert "information_schema.columns" in queries["columns_query"].lower()
    assert "information_schema.tables" in queries["tables_query"].lower()


def test_schema_profile_queries_are_readonly_selects():
    queries = extract_query_constants(read_profile_source())

    forbidden_statements = (
        "insert ",
        "update ",
        "delete ",
        "drop ",
        "alter ",
        "create ",
        "truncate ",
    )

    for query in queries.values():
        normalized = query.strip().lower()

        assert normalized.startswith("select")

        for keyword in forbidden_statements:
            assert keyword not in normalized


def test_schema_profile_checks_readonly_transaction_settings():
    source = read_profile_source().lower()

    assert "transaction_read_only" in source
    assert "default_transaction_read_only" in source
