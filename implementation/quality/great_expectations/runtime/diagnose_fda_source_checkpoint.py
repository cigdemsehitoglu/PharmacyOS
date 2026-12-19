
import os
import ast
import inspect
import json
import traceback

from pathlib import Path

import pandas as pd

from dotenv import dotenv_values
from sqlalchemy import text
from sqlalchemy.engine import URL

import great_expectations as gx


ROOT = Path(
    r"E:\Projects\pharmacy-management-system"
)

RUNTIME_DIR = (
    ROOT
    / "implementation"
    / "quality"
    / "great_expectations"
    / "runtime"
)

# ============================================================
# 1. LOAD ORIGINAL HELPER WITHOUT IMPORTING ITS SCRIPT
# ============================================================

original_script = (
    RUNTIME_DIR
    / "create_source_result_checkpoints.py"
)

original_source = original_script.read_text(
    encoding="utf-8"
)

original_tree = ast.parse(original_source)

helper_node = next(
    (
        node
        for node in original_tree.body
        if isinstance(node, ast.FunctionDef)
        and node.name == "get_validation_success"
    ),
    None,
)

if helper_node is None:
    raise RuntimeError(
        "Original success helper was not found."
    )

helper_module = ast.Module(
    body=[helper_node],
    type_ignores=[],
)

helper_namespace = {}

exec(
    compile(
        helper_module,
        str(original_script),
        "exec",
    ),
    helper_namespace,
)

get_validation_success = helper_namespace[
    "get_validation_success"
]

print("ORIGINAL_SUCCESS_HELPER_LOADED: PASS")
print("HELPER_SOURCE:")
print(
    ast.get_source_segment(
        original_source,
        helper_node,
    )
)


# ============================================================
# 2. LOAD LATEST SOURCE RESULT DATA
# ============================================================

RESULTS_DIR = (
    ROOT
    / "implementation"
    / "quality"
    / "great_expectations"
    / "results"
)

csv_files = sorted(
    RESULTS_DIR.glob(
        "GX_SOURCE_QUALITY_CHECKS_*.csv"
    ),
    key=lambda path: path.stat().st_mtime,
    reverse=True,
)

if not csv_files:
    raise FileNotFoundError(
        "Source quality CSV was not found."
    )

source_csv = csv_files[0]

dataframe = pd.read_csv(source_csv)

fda_checks = [
    "PRODUCT_ID_NULL",
    "PRODUCT_ID_DUPLICATES",
    "PACKAGE_PRODUCT_ORPHANS",
]

fda_dataframe = dataframe[
    dataframe["check_name"].isin(fda_checks)
].copy()

print("\nSOURCE_CSV:", source_csv.name)
print("SOURCE_DATAFRAME_SHAPE:", dataframe.shape)
print("FDA_DATAFRAME_SHAPE:", fda_dataframe.shape)
print(
    "FDA_CHECK_NAMES:",
    fda_dataframe["check_name"].tolist(),
)

print("\nFDA INPUT:")
print(
    fda_dataframe.to_string(index=False)
)


# ============================================================
# 3. PREPARE GX READ-ONLY CONNECTION
# ============================================================

values = dotenv_values(
    ROOT / ".env"
)

required_keys = [
    "DB_HOST",
    "DB_PORT",
    "DB_NAME",
    "DB_USER",
    "DB_PASSWORD",
]

missing = [
    key
    for key in required_keys
    if not values.get(key)
]

if missing:
    raise RuntimeError(
        "Missing database variables: "
        + ", ".join(missing)
    )

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=values["DB_USER"],
    password=values["DB_PASSWORD"],
    host=values["DB_HOST"],
    port=int(values["DB_PORT"]),
    database=values["DB_NAME"],
    query={
        "options": "-c default_transaction_read_only=on"
    },
)

os.environ[
    "PHARMACYOS_GX_POSTGRES_CONNECTION_STRING"
] = connection_url.render_as_string(
    hide_password=False
)

context = gx.get_context(
    context_root_dir=str(
        ROOT
        / "implementation"
        / "quality"
        / "gx"
    )
)

datasource = context.data_sources.get(
    "pharmacyos_postgres"
)

engine = datasource.get_execution_engine().engine

with engine.connect() as connection:

    transaction_read_only = connection.execute(
        text("SHOW transaction_read_only")
    ).scalar()

    default_read_only = connection.execute(
        text("SHOW default_transaction_read_only")
    ).scalar()

print("\nTRANSACTION_READ_ONLY:", transaction_read_only)
print("DEFAULT_TRANSACTION_READ_ONLY:", default_read_only)

if (
    str(transaction_read_only).lower() != "on"
    or str(default_read_only).lower() != "on"
):
    raise RuntimeError(
        "GX PostgreSQL connection is not read-only."
    )


# ============================================================
# 4. INSPECT FDA SUITE AND CHECKPOINT
# ============================================================

checkpoint_name = (
    "pharmacyos_fda_source_result_v1_checkpoint"
)

checkpoint = context.checkpoints.get(
    checkpoint_name
)

print("\nCHECKPOINT:", checkpoint.name)
print("CHECKPOINT_TYPE:", type(checkpoint).__name__)

print(
    "CHECKPOINT_RUN_SIGNATURE:",
    inspect.signature(checkpoint.run),
)

validation_definitions = getattr(
    checkpoint,
    "validation_definitions",
    None,
)

if callable(validation_definitions):
    validation_definitions = validation_definitions()

validation_definitions = list(
    validation_definitions or []
)

print(
    "VALIDATION_DEFINITION_COUNT:",
    len(validation_definitions),
)

for validation in validation_definitions:

    suite = getattr(
        validation,
        "suite",
        None,
    )

    print("\nVALIDATION:", getattr(validation, "name", None))
    print("SUITE:", getattr(suite, "name", None))

    expectations = getattr(
        suite,
        "expectations",
        [],
    ) or []

    print(
        "EXPECTATION_COUNT:",
        len(expectations),
    )

    for index, expectation in enumerate(
        expectations,
        start=1,
    ):
        try:
            config = expectation.model_dump(
                exclude_none=True
            )
        except Exception:
            config = str(expectation)

        print(
            f"EXPECTATION_{index}:",
            json.dumps(
                config,
                default=str,
            )[:900],
        )


# ============================================================
# 5. RUN FDA CHECKPOINT ONLY
# ============================================================

print("\n" + "=" * 72)
print("FDA CHECKPOINT DIAGNOSTIC RUN")
print("=" * 72)

try:
    result = checkpoint.run(
        batch_parameters={
            "dataframe": fda_dataframe
        }
    )

except Exception as exc:

    print("CHECKPOINT_EXCEPTION:", type(exc).__name__)
    print("ERROR_MESSAGE:", str(exc))
    traceback.print_exc(limit=6)

    raise


# ============================================================
# 6. INSPECT RESULT OBJECT
# ============================================================

def get_value(obj, name):
    if isinstance(obj, dict):
        return obj.get(name)

    return getattr(
        obj,
        name,
        None,
    )


print("\nRESULT_TYPE:", type(result).__name__)

print(
    "DIRECT_SUCCESS:",
    repr(get_value(result, "success")),
)

print(
    "DIRECT_SUCCESS_TYPE:",
    type(get_value(result, "success")).__name__,
)

print(
    "ORIGINAL_HELPER_SUCCESS:",
    get_validation_success(result),
)

run_results = get_value(
    result,
    "run_results",
)

print(
    "RUN_RESULTS_TYPE:",
    type(run_results).__name__,
)

print(
    "RUN_RESULTS_COUNT:",
    len(run_results)
    if isinstance(run_results, dict)
    else "NOT_DICTIONARY",
)


# ============================================================
# 7. INSPECT NESTED VALIDATION RESULTS
# ============================================================

def inspect_validation(validation, label):

    if validation is None:
        return

    print("\nVALIDATION RESULT:", label)
    print(
        "TYPE:",
        type(validation).__name__,
    )

    validation_success = get_value(
        validation,
        "success",
    )

    print(
        "SUCCESS:",
        repr(validation_success),
    )

    statistics = get_value(
        validation,
        "statistics",
    )

    print(
        "STATISTICS:",
        json.dumps(
            statistics,
            default=str,
        )[:2000],
    )

    results = get_value(
        validation,
        "results",
    )

    if results is None:
        print("RESULTS: NOT_AVAILABLE")
        return

    print(
        "EXPECTATION_RESULT_COUNT:",
        len(results),
    )

    for index, item in enumerate(
        results,
        start=1,
    ):

        success = get_value(
            item,
            "success",
        )

        config = get_value(
            item,
            "expectation_config",
        )

        expectation_type = get_value(
            config,
            "type",
        )

        if success is not True:

            print("\nFAILED_EXPECTATION:", index)
            print(
                "EXPECTATION_TYPE:",
                expectation_type,
            )

            expectation_result = get_value(
                item,
                "result",
            )

            print(
                "RESULT_DETAIL:",
                json.dumps(
                    expectation_result,
                    default=str,
                )[:1800],
            )

            exception_info = get_value(
                item,
                "exception_info",
            )

            if exception_info:
                print(
                    "EXCEPTION_INFO:",
                    json.dumps(
                        exception_info,
                        default=str,
                    )[:1800],
                )


if isinstance(run_results, dict):

    for index, (key, item) in enumerate(
        run_results.items(),
        start=1,
    ):

        print("\n" + "-" * 64)
        print("RUN_RESULT:", index)
        print("IDENTIFIER:", str(key)[:300])
        print("ITEM_TYPE:", type(item).__name__)

        validation = get_value(
            item,
            "validation_result",
        )

        if validation is None:
            validation = item

        inspect_validation(
            validation,
            str(key),
        )


# ============================================================
# 8. CHECKPOINT SUMMARY
# ============================================================

print("\n" + "=" * 72)
print("CHECKPOINT RESULT SUMMARY")
print("=" * 72)

try:
    description = result.describe()

    print(
        json.dumps(
            description,
            indent=2,
            default=str,
        )[:6000],
    )

except Exception as exc:
    print(
        "DESCRIPTION_ERROR:",
        type(exc).__name__,
        str(exc)[:1000],
    )

print("\nFDA_DIAGNOSTIC_COMPLETE")
print("DATABASE_SCHEMA_MODIFIED: NO")
print("GX_SUITE_MODIFIED: NO")
print("GX_CHECKPOINT_MODIFIED: NO")
