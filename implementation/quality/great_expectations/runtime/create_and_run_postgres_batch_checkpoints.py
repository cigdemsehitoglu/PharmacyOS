
import os
import sys
import csv
import json

from pathlib import Path
from datetime import datetime, timezone

from dotenv import dotenv_values
from sqlalchemy import text
from sqlalchemy.engine import URL

import great_expectations as gx

from great_expectations.core.expectation_suite import (
    ExpectationSuite,
)

from great_expectations.core.validation_definition import (
    ValidationDefinition,
)

from great_expectations.expectations import (
    ExpectColumnValuesToBeBetween,
    ExpectTableRowCountToEqual,
)


# ============================================================
# 1. CONFIGURATION
# ============================================================

ROOT = Path(
    r"E:\Projects\pharmacy-management-system"
)

ENV_FILE = ROOT / ".env"

CONTEXT_DIR = (
    ROOT
    / "implementation"
    / "quality"
    / "gx"
)

RESULTS_DIR = (
    ROOT
    / "implementation"
    / "quality"
    / "great_expectations"
    / "results"
    / "postgres_batch_checkpoints"
)

RESULTS_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

timestamp = datetime.now(
    timezone.utc
).strftime("%Y%m%d_%H%M%S")


# ============================================================
# 2. DATABASE CONNECTION
# ============================================================

env_values = dotenv_values(ENV_FILE)

required_keys = [
    "DB_HOST",
    "DB_PORT",
    "DB_NAME",
    "DB_USER",
    "DB_PASSWORD",
]

missing_keys = [
    key
    for key in required_keys
    if not env_values.get(key)
]

if missing_keys:
    raise RuntimeError(
        "Missing database environment variables: "
        + ", ".join(missing_keys)
    )

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=env_values["DB_USER"],
    password=env_values["DB_PASSWORD"],
    host=env_values["DB_HOST"],
    port=int(env_values["DB_PORT"]),
    database=env_values["DB_NAME"],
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
    context_root_dir=str(CONTEXT_DIR)
)

datasource = context.data_sources.get(
    "pharmacyos_postgres"
)

if type(datasource).__name__ != "PostgresDatasource":
    raise RuntimeError(
        "Unexpected PostgreSQL Data Source type."
    )


# Verify both read-only settings before any batch operation.
execution_engine = datasource.get_execution_engine()
sqlalchemy_engine = execution_engine.engine

with sqlalchemy_engine.connect() as connection:

    transaction_read_only = connection.execute(
        text("SHOW transaction_read_only")
    ).scalar()

    default_transaction_read_only = connection.execute(
        text("SHOW default_transaction_read_only")
    ).scalar()

print("GX_TRANSACTION_READ_ONLY:", transaction_read_only)
print(
    "GX_DEFAULT_TRANSACTION_READ_ONLY:",
    default_transaction_read_only,
)

if str(transaction_read_only).lower() != "on":
    raise RuntimeError(
        "GX transaction is not read-only."
    )

if str(default_transaction_read_only).lower() != "on":
    raise RuntimeError(
        "GX default transaction is not read-only."
    )


# ============================================================
# 3. READ-ONLY BATCH SUMMARY QUERIES
# ============================================================

MODEL_DEFINITIONS = [

    {
        "key": "RXNORM",
        "source_table": "public.rxnorm_fda_package_crosswalk",
        "model_table": "intermediate.int_rxnorm_package_match",
        "primary_key": "crosswalk_id",
        "asset_name": "gx_batch_rxnorm_package_summary_v1",
        "batch_name": "rxnorm_package_whole_table_v1",
        "suite_name": "pharmacyos_rxnorm_package_batch_v1_suite",
        "validation_name": "pharmacyos_rxnorm_package_batch_v1_validation",
        "checkpoint_name": "pharmacyos_rxnorm_package_batch_v1_checkpoint",
        "expectation_columns": [
            "row_count_delta",
            "model_null_key_count",
            "model_duplicate_key_groups",
        ],
        "query": """
            SELECT
                (
                    SELECT COUNT(*)::BIGINT
                    FROM public.rxnorm_fda_package_crosswalk
                ) AS source_row_count,

                (
                    SELECT COUNT(*)::BIGINT
                    FROM intermediate.int_rxnorm_package_match
                ) AS model_row_count,

                (
                    (
                        SELECT COUNT(*)
                        FROM intermediate.int_rxnorm_package_match
                    )
                    -
                    (
                        SELECT COUNT(*)
                        FROM public.rxnorm_fda_package_crosswalk
                    )
                )::BIGINT AS row_count_delta,

                (
                    SELECT COUNT(*)::BIGINT
                    FROM intermediate.int_rxnorm_package_match
                    WHERE crosswalk_id IS NULL
                ) AS model_null_key_count,

                (
                    SELECT COUNT(*)::BIGINT
                    FROM (
                        SELECT crosswalk_id
                        FROM intermediate.int_rxnorm_package_match
                        WHERE crosswalk_id IS NOT NULL
                        GROUP BY crosswalk_id
                        HAVING COUNT(*) > 1
                    ) duplicate_keys
                ) AS model_duplicate_key_groups
        """,
    },

    {
        "key": "DAILYMED",
        "source_table": "public.dailymed_label_products",
        "model_table": "intermediate.int_dailymed_label_product",
        "primary_key": "label_product_id",
        "asset_name": "gx_batch_dailymed_label_product_summary_v1",
        "batch_name": "dailymed_label_product_whole_table_v1",
        "suite_name": "pharmacyos_dailymed_label_product_batch_v1_suite",
        "validation_name": "pharmacyos_dailymed_label_product_batch_v1_validation",
        "checkpoint_name": "pharmacyos_dailymed_label_product_batch_v1_checkpoint",
        "expectation_columns": [
            "row_count_delta",
            "model_null_key_count",
            "model_duplicate_key_groups",
        ],
        "query": """
            SELECT
                (
                    SELECT COUNT(*)::BIGINT
                    FROM public.dailymed_label_products
                ) AS source_row_count,

                (
                    SELECT COUNT(*)::BIGINT
                    FROM intermediate.int_dailymed_label_product
                ) AS model_row_count,

                (
                    (
                        SELECT COUNT(*)
                        FROM intermediate.int_dailymed_label_product
                    )
                    -
                    (
                        SELECT COUNT(*)
                        FROM public.dailymed_label_products
                    )
                )::BIGINT AS row_count_delta,

                (
                    SELECT COUNT(*)::BIGINT
                    FROM intermediate.int_dailymed_label_product
                    WHERE label_product_id IS NULL
                ) AS model_null_key_count,

                (
                    SELECT COUNT(*)::BIGINT
                    FROM (
                        SELECT label_product_id
                        FROM intermediate.int_dailymed_label_product
                        WHERE label_product_id IS NOT NULL
                        GROUP BY label_product_id
                        HAVING COUNT(*) > 1
                    ) duplicate_keys
                ) AS model_duplicate_key_groups
        """,
    },

    {
        "key": "RXCLASS",
        "source_table": "public.rxclass_memberships",
        "model_table": "intermediate.int_rxclass_membership",
        "primary_key": "membership_id",
        "asset_name": "gx_batch_rxclass_membership_summary_v1",
        "batch_name": "rxclass_membership_whole_table_v1",
        "suite_name": "pharmacyos_rxclass_membership_batch_v1_suite",
        "validation_name": "pharmacyos_rxclass_membership_batch_v1_validation",
        "checkpoint_name": "pharmacyos_rxclass_membership_batch_v1_checkpoint",
        "expectation_columns": [
            "row_count_delta",
            "model_null_key_count",
            "model_duplicate_key_groups",
            "model_missing_sample_scope_rows",
            "model_missing_version_status_rows",
        ],
        "query": """
            SELECT
                (
                    SELECT COUNT(*)::BIGINT
                    FROM public.rxclass_memberships
                ) AS source_row_count,

                (
                    SELECT COUNT(*)::BIGINT
                    FROM intermediate.int_rxclass_membership
                ) AS model_row_count,

                (
                    (
                        SELECT COUNT(*)
                        FROM intermediate.int_rxclass_membership
                    )
                    -
                    (
                        SELECT COUNT(*)
                        FROM public.rxclass_memberships
                    )
                )::BIGINT AS row_count_delta,

                (
                    SELECT COUNT(*)::BIGINT
                    FROM intermediate.int_rxclass_membership
                    WHERE membership_id IS NULL
                ) AS model_null_key_count,

                (
                    SELECT COUNT(*)::BIGINT
                    FROM (
                        SELECT membership_id
                        FROM intermediate.int_rxclass_membership
                        WHERE membership_id IS NOT NULL
                        GROUP BY membership_id
                        HAVING COUNT(*) > 1
                    ) duplicate_keys
                ) AS model_duplicate_key_groups,

                (
                    SELECT COUNT(*)::BIGINT
                    FROM intermediate.int_rxclass_membership
                    WHERE NULLIF(BTRIM(sample_scope), '') IS NULL
                ) AS model_missing_sample_scope_rows,

                (
                    SELECT COUNT(*)::BIGINT
                    FROM intermediate.int_rxclass_membership
                    WHERE NULLIF(
                        BTRIM(membership_version_status),
                        ''
                    ) IS NULL
                ) AS model_missing_version_status_rows
        """,
    },
]


# ============================================================
# 4. OBJECT LOOKUP HELPERS
# ============================================================

def manager_get_or_none(manager, name):
    try:
        return manager.get(name)
    except Exception:
        return None


def collection_names(collection):
    if collection is None:
        return []

    if callable(collection):
        try:
            collection = collection()
        except Exception:
            return []

    if isinstance(collection, dict):
        items = list(collection.values())
    else:
        try:
            items = list(collection)
        except Exception:
            return []

    names = []

    for item in items:
        if isinstance(item, str):
            names.append(item)
        else:
            item_name = getattr(
                item,
                "name",
                None,
            )

            if item_name:
                names.append(str(item_name))

    return names


def safe_json(value):
    if value is None:
        return None

    if isinstance(value, (str, int, float, bool)):
        return value

    if isinstance(value, dict):
        return {
            str(key): safe_json(item)
            for key, item in value.items()
        }

    if isinstance(value, (list, tuple)):
        return [
            safe_json(item)
            for item in value
        ]

    if hasattr(value, "describe"):
        try:
            return safe_json(value.describe())
        except Exception:
            pass

    if hasattr(value, "isoformat"):
        try:
            return value.isoformat()
        except Exception:
            pass

    return str(value)


# ============================================================
# 5. GET OR CREATE QUERY ASSETS AND BATCH DEFINITIONS
# ============================================================

asset_records = []

for definition in MODEL_DEFINITIONS:

    asset_name = definition["asset_name"]

    asset = None

    try:
        asset = datasource.get_asset(
            asset_name
        )
    except Exception:
        asset = None

    if asset is None:

        asset = datasource.add_query_asset(
            name=asset_name,
            query=definition["query"],
        )

        asset_status = "CREATED"

    else:

        stored_query = getattr(
            asset,
            "query",
            None,
        )

        if (
            stored_query is not None
            and stored_query.strip()
            != definition["query"].strip()
        ):
            raise RuntimeError(
                "Existing Query Asset SQL differs from "
                f"the reviewed SQL: {asset_name}"
            )

        asset_status = "REUSED"

    batch_names = collection_names(
        getattr(
            asset,
            "batch_definitions",
            None,
        )
    )

    if definition["batch_name"] in batch_names:

        batch_definition = asset.get_batch_definition(
            definition["batch_name"]
        )

        batch_status = "REUSED"

    else:

        batch_definition = (
            asset.add_batch_definition_whole_table(
                name=definition["batch_name"]
            )
        )

        batch_status = "CREATED"

    asset_records.append({
        "model": definition["key"],
        "asset_name": asset_name,
        "asset_status": asset_status,
        "batch_definition": definition["batch_name"],
        "batch_status": batch_status,
    })

    definition["asset"] = asset
    definition["batch_definition_object"] = batch_definition

    print(
        "ASSET:",
        asset_name,
        "|",
        asset_status,
        "| BATCH:",
        batch_status,
    )


# ============================================================
# 6. CREATE EXPECTATION SUITES
# ============================================================

suite_records = []

for definition in MODEL_DEFINITIONS:

    suite_name = definition["suite_name"]

    existing_suite = manager_get_or_none(
        context.suites,
        suite_name,
    )

    expected_names = [
        ExpectTableRowCountToEqual.__name__,
    ] + [
        ExpectColumnValuesToBeBetween.__name__
        for _ in definition["expectation_columns"]
    ]

    if existing_suite is not None:

        existing_names = [
            type(expectation).__name__
            for expectation in existing_suite.expectations
        ]

        if existing_names != expected_names:
            raise RuntimeError(
                "Existing suite does not match the "
                f"expected v1 definition: {suite_name}"
            )

        suite = existing_suite
        suite_status = "REUSED"

    else:

        expectations = [
            ExpectTableRowCountToEqual(
                value=1,
                description=(
                    "The batch summary query must return "
                    "exactly one summary row."
                ),
            )
        ]

        for column in definition["expectation_columns"]:

            description = (
                f"{column} must equal zero under the "
                "batch integrity invariant."
            )

            expectations.append(
                ExpectColumnValuesToBeBetween(
                    column=column,
                    min_value=0,
                    max_value=0,
                    description=description,
                )
            )

        suite = ExpectationSuite(
            name=suite_name,
            expectations=expectations,
        )

        suite = context.suites.add(
            suite
        )

        suite_status = "CREATED"

    suite_records.append({
        "model": definition["key"],
        "suite": suite_name,
        "expectation_count": len(suite.expectations),
        "status": suite_status,
    })

    definition["suite_object"] = suite

    print(
        "SUITE:",
        suite_name,
        "|",
        suite_status,
        "| EXPECTATIONS:",
        len(suite.expectations),
    )


# ============================================================
# 7. CREATE VALIDATION DEFINITIONS
# ============================================================

validation_records = []

for definition in MODEL_DEFINITIONS:

    validation_name = definition["validation_name"]

    existing_validation = manager_get_or_none(
        context.validation_definitions,
        validation_name,
    )

    if existing_validation is not None:

        validation = existing_validation

        validation_status = "REUSED"

    else:

        validation = ValidationDefinition(
            name=validation_name,
            data=definition["batch_definition_object"],
            suite=definition["suite_object"],
        )

        validation = context.validation_definitions.add(
            validation
        )

        validation_status = "CREATED"

    validation_records.append({
        "model": definition["key"],
        "validation_definition": validation_name,
        "status": validation_status,
    })

    definition["validation_object"] = validation

    print(
        "VALIDATION DEFINITION:",
        validation_name,
        "|",
        validation_status,
    )


# ============================================================
# 8. CREATE CHECKPOINTS
# ============================================================

checkpoint_records = []

for definition in MODEL_DEFINITIONS:

    checkpoint_name = definition["checkpoint_name"]

    existing_checkpoint = manager_get_or_none(
        context.checkpoints,
        checkpoint_name,
    )

    if existing_checkpoint is not None:

        checkpoint = existing_checkpoint

        validation_names = collection_names(
            getattr(
                checkpoint,
                "validation_definitions",
                None,
            )
        )

        if validation_names and (
            definition["validation_name"]
            not in validation_names
        ):
            raise RuntimeError(
                "Existing checkpoint has unexpected "
                f"validation definitions: {checkpoint_name}"
            )

        checkpoint_status = "REUSED"

    else:

        checkpoint = gx.Checkpoint(
            name=checkpoint_name,
            validation_definitions=[
                definition["validation_object"]
            ],
            actions=[],
            result_format="SUMMARY",
        )

        checkpoint = context.checkpoints.add(
            checkpoint
        )

        checkpoint_status = "CREATED"

    checkpoint_records.append({
        "model": definition["key"],
        "checkpoint": checkpoint_name,
        "status": checkpoint_status,
    })

    definition["checkpoint_object"] = checkpoint

    print(
        "CHECKPOINT:",
        checkpoint_name,
        "|",
        checkpoint_status,
    )


# ============================================================
# 9. RUN ALL THREE CHECKPOINTS
# ============================================================

run_records = []

for definition in MODEL_DEFINITIONS:

    checkpoint = definition["checkpoint_object"]

    print(
        "\nRUNNING CHECKPOINT:",
        definition["checkpoint_name"],
        flush=True,
    )

    started_at = datetime.now(
        timezone.utc
    ).isoformat()

    try:

        checkpoint_result = checkpoint.run()

        success = getattr(
            checkpoint_result,
            "success",
            None,
        )

        if success is None:

            run_results = getattr(
                checkpoint_result,
                "run_results",
                {},
            )

            if isinstance(run_results, dict):
                validation_results = list(
                    run_results.values()
                )
            else:
                validation_results = []

            validation_successes = [
                getattr(item, "success", None)
                for item in validation_results
            ]

            if (
                validation_successes
                and all(
                    value is True
                    for value in validation_successes
                )
            ):
                success = True

            elif any(
                value is False
                for value in validation_successes
            ):
                success = False

        checkpoint_success = (
            success is True
        )

        try:
            description = checkpoint_result.describe()
        except Exception:
            description = str(checkpoint_result)

        record = {
            "model": definition["key"],
            "checkpoint": definition["checkpoint_name"],
            "started_at_utc": started_at,
            "finished_at_utc": datetime.now(
                timezone.utc
            ).isoformat(),
            "success": checkpoint_success,
            "status": (
                "PASS"
                if checkpoint_success
                else "FAIL_OR_UNRESOLVED"
            ),
            "result_description": safe_json(
                description
            ),
        }

    except Exception as exc:

        record = {
            "model": definition["key"],
            "checkpoint": definition["checkpoint_name"],
            "started_at_utc": started_at,
            "finished_at_utc": datetime.now(
                timezone.utc
            ).isoformat(),
            "success": False,
            "status": "EXECUTION_ERROR",
            "error_type": type(exc).__name__,
            "error_message": str(exc),
        }

    run_records.append(record)

    print(
        "CHECKPOINT_RESULT:",
        record["status"],
    )


# ============================================================
# 10. SAVE RESULTS
# ============================================================

passed_count = sum(
    record["status"] == "PASS"
    for record in run_records
)

non_pass_count = (
    len(run_records) - passed_count
)

overall_status = (
    "PASS"
    if len(run_records) == 3 and non_pass_count == 0
    else "FAIL_OR_REVIEW"
)

summary = {
    "timestamp_utc": datetime.now(
        timezone.utc
    ).isoformat(),
    "gx_version": gx.__version__,
    "overall_status": overall_status,
    "data_source": "pharmacyos_postgres",
    "read_only_verified": True,
    "checkpoint_count": len(run_records),
    "passed_count": passed_count,
    "non_pass_count": non_pass_count,
    "assets": asset_records,
    "suites": suite_records,
    "validation_definitions": validation_records,
    "checkpoints": checkpoint_records,
    "runs": run_records,
    "policy_boundary": {
        "row_count_preservation": "LOGICAL_INVARIANT",
        "model_key_nulls": "LOGICAL_INVARIANT",
        "model_key_duplicates": "LOGICAL_INVARIANT",
        "rxclass_provenance_metadata": "REQUIRED_METADATA_INVARIANT",
        "baseline_distribution_thresholds_activated": False,
        "source_volume_thresholds_activated": False,
    },
    "execution_boundary": {
        "database_transaction_read_only": True,
        "database_schema_modified": False,
        "existing_pandas_checkpoints_modified": False,
        "existing_gx_suites_overwritten": False,
    },
}

json_path = (
    RESULTS_DIR
    / f"GX_POSTGRES_BATCH_CHECKPOINTS_{timestamp}.json"
)

csv_path = (
    RESULTS_DIR
    / f"GX_POSTGRES_BATCH_CHECKPOINTS_{timestamp}.csv"
)

markdown_path = (
    RESULTS_DIR
    / f"GX_POSTGRES_BATCH_CHECKPOINTS_{timestamp}.md"
)

json_path.write_text(
    json.dumps(
        summary,
        indent=2,
        default=str,
    ),
    encoding="utf-8",
)

csv_fields = [
    "model",
    "checkpoint",
    "started_at_utc",
    "finished_at_utc",
    "success",
    "status",
    "error_type",
    "error_message",
]

with csv_path.open(
    "w",
    newline="",
    encoding="utf-8",
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=csv_fields,
        extrasaction="ignore",
    )

    writer.writeheader()
    writer.writerows(run_records)


markdown_lines = [
    "# PharmacyOS PostgreSQL Batch Checkpoint Results",
    "",
    f"- Timestamp UTC: {summary['timestamp_utc']}",
    f"- GX version: {gx.__version__}",
    f"- Overall status: {overall_status}",
    f"- Checkpoints executed: {len(run_records)}",
    f"- Passed: {passed_count}",
    f"- Non-pass: {non_pass_count}",
    "",
    "| Model | Checkpoint | Result |",
    "|---|---|---|",
]

for record in run_records:
    markdown_lines.append(
        f"| {record['model']} "
        f"| {record['checkpoint']} "
        f"| {record['status']} |"
    )

markdown_lines.extend([
    "",
    "## Policy boundaries",
    "",
    "- Controls validate row preservation and model key integrity.",
    "- RxClass controls also validate required sample and version metadata.",
    "- No source volume or distribution baseline thresholds were activated.",
    "- Existing pandas Checkpoints and Suites were not overwritten.",
    "- PostgreSQL was accessed with read-only transactions.",
    "",
])

markdown_path.write_text(
    "\n".join(markdown_lines),
    encoding="utf-8",
    newline="\n",
)


# ============================================================
# 11. VERIFY PERSISTED OBJECT COUNTS
# ============================================================

print("\n" + "=" * 72)
print("GX PERSISTED OBJECT VERIFICATION")
print("=" * 72)

print(
    "TOTAL_SUITES:",
    len(list(context.suites.all())),
)

print(
    "TOTAL_VALIDATION_DEFINITIONS:",
    len(list(context.validation_definitions.all())),
)

print(
    "TOTAL_CHECKPOINTS:",
    len(list(context.checkpoints.all())),
)

for definition in MODEL_DEFINITIONS:

    print(
        definition["key"],
        "| ASSET:",
        definition["asset_name"],
        "| SUITE:",
        definition["suite_name"],
        "| VALIDATION:",
        definition["validation_name"],
        "| CHECKPOINT:",
        definition["checkpoint_name"],
    )


# ============================================================
# 12. FINAL SUMMARY
# ============================================================

print("\n" + "=" * 72)
print("GREAT EXPECTATIONS POSTGRESQL BATCH SUMMARY")
print("=" * 72)

print("GX_VERSION:", gx.__version__)
print("OVERALL_STATUS:", overall_status)
print("CHECKPOINT_COUNT:", len(run_records))
print("PASSED_COUNT:", passed_count)
print("NON_PASS_COUNT:", non_pass_count)

print("\nJSON_REPORT:", json_path)
print("CSV_REPORT:", csv_path)
print("MARKDOWN_REPORT:", markdown_path)

print("\nGX_TRANSACTION_READ_ONLY: VERIFIED")
print("DATABASE_SCHEMA_MODIFIED: NO")
print("EXISTING_PANDAS_CHECKPOINTS_MODIFIED: NO")
print("BASELINE_DISTRIBUTION_THRESHOLDS_ACTIVATED: NO")

if overall_status != "PASS":
    sys.exit(1)

print("\nGX_POSTGRES_BATCH_CHECKPOINTS: PASS")
