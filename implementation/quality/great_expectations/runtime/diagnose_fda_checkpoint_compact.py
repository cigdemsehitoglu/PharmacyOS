
import os
import ast
import json

from pathlib import Path
from dotenv import dotenv_values
from sqlalchemy.engine import URL

import pandas as pd
import great_expectations as gx


ROOT = Path(
    r"E:\Projects\pharmacy-management-system"
)

RUNTIME_DIR = (
    ROOT / "implementation"
    / "quality"
    / "great_expectations"
    / "runtime"
)

RESULTS_DIR = (
    ROOT / "implementation"
    / "quality"
    / "great_expectations"
    / "results"
)

AUDIT_DIR = (
    ROOT / "implementation"
    / "orchestration"
    / "airflow"
    / "audit"
)

# Extract the existing helper without importing the original script.
original_path = (
    RUNTIME_DIR
    / "create_source_result_checkpoints.py"
)

original_source = original_path.read_text(
    encoding="utf-8"
)

tree = ast.parse(original_source)

helper_node = next(
    node for node in tree.body
    if isinstance(node, ast.FunctionDef)
    and node.name == "get_validation_success"
)

helper_module = ast.Module(
    body=[helper_node],
    type_ignores=[],
)

namespace = {}

exec(
    compile(helper_module, str(original_path), "exec"),
    namespace,
)

get_validation_success = namespace[
    "get_validation_success"
]


# Load current source-quality results.
csv_files = sorted(
    RESULTS_DIR.glob("GX_SOURCE_QUALITY_CHECKS_*.csv"),
    key=lambda p: p.stat().st_mtime,
    reverse=True,
)

if not csv_files:
    raise FileNotFoundError(
        "Source quality CSV not found."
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

if len(fda_dataframe) != 3:
    raise RuntimeError(
        "FDA source group must contain exactly three checks."
    )


# Configure read-only PostgreSQL connection.
values = dotenv_values(
    ROOT / ".env"
)

required = [
    "DB_HOST",
    "DB_PORT",
    "DB_NAME",
    "DB_USER",
    "DB_PASSWORD",
]

missing = [
    key for key in required
    if not values.get(key)
]

if missing:
    raise RuntimeError(
        "Missing database variables: "
        + ", ".join(missing)
    )

url = URL.create(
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
] = url.render_as_string(
    hide_password=False
)

context = gx.get_context(
    context_root_dir=str(
        ROOT / "implementation" / "quality" / "gx"
    )
)

checkpoint = context.checkpoints.get(
    "pharmacyos_fda_source_result_v1_checkpoint"
)

# Run FDA only.
result = checkpoint.run(
    batch_parameters={
        "dataframe": fda_dataframe
    }
)


def value(obj, key):
    if isinstance(obj, dict):
        return obj.get(key)
    return getattr(obj, key, None)


def json_safe(obj):
    if obj is None or isinstance(
        obj,
        (str, int, float, bool),
    ):
        return obj

    if isinstance(obj, dict):
        return {
            str(k): json_safe(v)
            for k, v in obj.items()
        }

    if isinstance(obj, (list, tuple)):
        return [
            json_safe(x)
            for x in obj
        ]

    if hasattr(obj, "model_dump"):
        try:
            return json_safe(
                obj.model_dump(mode="json")
            )
        except Exception:
            pass

    if hasattr(obj, "to_json_dict"):
        try:
            return json_safe(
                obj.to_json_dict()
            )
        except Exception:
            pass

    if hasattr(obj, "isoformat"):
        try:
            return obj.isoformat()
        except Exception:
            pass

    return str(obj)


def inspect_validation(validation):
    if validation is None:
        return None

    validation_results = value(
        validation,
        "results",
    ) or []

    expectations = []

    for item in validation_results:
        config = value(
            item,
            "expectation_config",
        )

        expectation_type = value(
            config,
            "type",
        )

        item_result = value(
            item,
            "result",
        )

        exception_info = value(
            item,
            "exception_info",
        )

        expectations.append({
            "expectation_type": expectation_type,
            "success": value(item, "success"),
            "result": json_safe(item_result),
            "exception_info": json_safe(exception_info),
        })

    return {
        "success": value(validation, "success"),
        "statistics": json_safe(
            value(validation, "statistics")
        ),
        "expectation_results": expectations,
    }


run_results = value(
    result,
    "run_results",
)

nested_results = []

if isinstance(run_results, dict):
    for key, item in run_results.items():

        validation = value(
            item,
            "validation_result",
        )

        if validation is None:
            validation = item

        nested_results.append({
            "identifier": str(key),
            "validation": inspect_validation(
                validation
            ),
        })


report = {
    "gx_version": gx.__version__,
    "source_csv": source_csv.name,
    "fda_input_rows": len(fda_dataframe),
    "fda_input_checks": fda_dataframe[
        "check_name"
    ].tolist(),
    "checkpoint_name": checkpoint.name,
    "checkpoint_result_type": type(result).__name__,
    "direct_success": value(result, "success"),
    "original_helper_success": get_validation_success(result),
    "run_results_type": type(run_results).__name__,
    "run_results_count": (
        len(run_results)
        if isinstance(run_results, dict)
        else None
    ),
    "nested_results": nested_results,
    "checkpoint_description": json_safe(
        result.describe()
    ) if hasattr(result, "describe") else None,
}

AUDIT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

output_path = (
    AUDIT_DIR
    / "GX_FDA_CHECKPOINT_DIAGNOSTIC.json"
)

output_path.write_text(
    json.dumps(
        report,
        indent=2,
        default=str,
    ),
    encoding="utf-8",
)

print("DIAGNOSTIC_FILE:", output_path)
print("DIRECT_SUCCESS:", report["direct_success"])
print(
    "ORIGINAL_HELPER_SUCCESS:",
    report["original_helper_success"],
)
print("RUN_RESULTS_COUNT:", report["run_results_count"])

for run in nested_results:
    validation = run["validation"]

    if validation is None:
        continue

    print("\nVALIDATION_SUCCESS:", validation["success"])
    print("STATISTICS:", validation["statistics"])

    for expectation in validation["expectation_results"]:
        if expectation["success"] is not True:
            print(
                "FAILED_EXPECTATION:",
                expectation["expectation_type"],
            )
            print(
                "RESULT:",
                json.dumps(
                    expectation["result"],
                    default=str,
                )[:1800],
            )
            print(
                "EXCEPTION:",
                json.dumps(
                    expectation["exception_info"],
                    default=str,
                )[:1200],
            )

print("\nFDA_DIAGNOSTIC_COMPLETE")
print("DATABASE_SCHEMA_MODIFIED: NO")
print("GX_SUITE_MODIFIED: NO")
