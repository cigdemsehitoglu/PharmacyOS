
import csv
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import great_expectations as gx


PROJECT_ROOT = Path(sys.argv[1]).resolve()

GX_DIR = (
    PROJECT_ROOT
    / "implementation"
    / "quality"
    / "great_expectations"
)

GX_CONTEXT_DIR = (
    PROJECT_ROOT
    / "implementation"
    / "quality"
    / "gx"
)

GX_RESULTS = GX_DIR / "results"

SOURCE_RESULT_CSV = (
    GX_RESULTS
    / "GX_SOURCE_QUALITY_CHECKS_20261217_124132.csv"
)

SUMMARY_CSV = (
    GX_RESULTS
    / "GX_SOURCE_RESULT_CHECKPOINT_RUN_20261217.csv"
)

SUMMARY_JSON = (
    GX_RESULTS
    / "GX_SOURCE_RESULT_CHECKPOINT_RUN_20261217.json"
)

SUMMARY_MD = (
    GX_DIR
    / "GX_SOURCE_RESULT_CHECKPOINT_IMPLEMENTATION_20261217.md"
)


def output(label, value):
    print(f"{label}: {value}", flush=True)


def serialize_result(result):
    if hasattr(result, "to_json_dict"):
        return result.to_json_dict()

    if hasattr(result, "model_dump"):
        return result.model_dump(mode="json")

    if hasattr(result, "dict"):
        return result.dict()

    return {"representation": str(result)}


def get_or_create(manager, name, creator):
    try:
        return manager.get(name), "REUSED"
    except Exception:
        return creator(), "CREATED"


def get_validation_success(checkpoint_result):
    direct_success = getattr(
        checkpoint_result,
        "success",
        None,
    )

    if isinstance(direct_success, bool):
        return direct_success

    run_results = getattr(
        checkpoint_result,
        "run_results",
        {},
    )

    successes = []

    if isinstance(run_results, dict):
        for item in run_results.values():
            validation_result = getattr(
                item,
                "validation_result",
                None,
            )

            if validation_result is None:
                continue

            success = getattr(
                validation_result,
                "success",
                None,
            )

            if isinstance(success, bool):
                successes.append(success)

    if successes:
        return all(successes)

    return None


def main():
    output("PYTHON_VERSION", sys.version.split()[0])
    output("GX_VERSION", gx.__version__)
    output("PANDAS_VERSION", pd.__version__)

    if gx.__version__ != "1.25.0":
        raise RuntimeError(
            f"Unexpected Great Expectations version: {gx.__version__}"
        )

    if not SOURCE_RESULT_CSV.is_file():
        raise FileNotFoundError(SOURCE_RESULT_CSV)

    with SOURCE_RESULT_CSV.open(
        "r",
        encoding="utf-8-sig",
        newline="",
    ) as file:
        source_rows = list(csv.DictReader(file))

    required_columns = {
        "check_name",
        "failure_status",
        "observed_value",
        "check_status",
    }

    if not source_rows:
        raise ValueError("Source result file is empty.")

    missing_columns = (
        required_columns
        - set(source_rows[0].keys())
    )

    if missing_columns:
        raise ValueError(
            f"Missing source result columns: {sorted(missing_columns)}"
        )

    if len(source_rows) != 11:
        raise ValueError(
            f"Expected 11 source results, found {len(source_rows)}"
        )

    source_check_map = {
        "FDA": [
            "PRODUCT_ID_DUPLICATES",
            "PRODUCT_ID_NULL",
            "PACKAGE_PRODUCT_ORPHANS",
        ],
        "DAILYMED": [
            "DAILYMED_LABEL_PRODUCT_NULL_KEYS",
            "DAILYMED_MISSING_TITLES",
        ],
        "NPPES": [
            "NPPES_NPI_DUPLICATES",
            "NPPES_NPI_NULL_KEYS",
        ],
        "RXCLASS": [
            "RXCLASS_MISSING_SAMPLE_SCOPE",
            "RXCLASS_MISSING_VERSION_STATUS",
        ],
        "RXNORM": [
            "RXNORM_CONCEPT_NULL_KEYS",
            "RXNORM_CROSSWALK_MISSING_NORMALIZED_NDC",
        ],
    }

    expected_names = {
        name
        for names in source_check_map.values()
        for name in names
    }

    actual_names = {
        row["check_name"]
        for row in source_rows
    }

    if actual_names != expected_names:
        raise ValueError(
            "Source control names do not match the expected inventory. "
            f"Missing={sorted(expected_names - actual_names)}; "
            f"Unexpected={sorted(actual_names - expected_names)}"
        )

    if len(actual_names) != len(source_rows):
        raise ValueError("Duplicate source check identifiers detected.")

    result_lookup = {
        row["check_name"]: row
        for row in source_rows
    }

    source_frames = {}

    for source, check_names in source_check_map.items():
        frame = pd.DataFrame(
            [
                result_lookup[name]
                for name in check_names
            ]
        ).copy()

        frame["source"] = source

        for column in [
            "check_name",
            "failure_status",
            "observed_value",
            "check_status",
            "source",
        ]:
            frame[column] = frame[column].astype("string")

        if frame.isna().any().any():
            raise ValueError(
                f"Null result metadata found for {source}."
            )

        source_frames[source] = frame

    output("SOURCE_RESULT_ROWS", len(source_rows))
    output("SOURCE_GROUPS", len(source_frames))

    # Load the existing GX context.
    context = gx.get_context(
        context_root_dir=str(GX_CONTEXT_DIR)
    )

    output("GX_CONTEXT", type(context).__name__)

    # Add one Pandas Data Source for all five source groups.
    datasource_name = (
        "pharmacyos_gx_source_results_pandas"
    )

    data_source, datasource_action = get_or_create(
        context.data_sources,
        datasource_name,
        lambda: context.data_sources.add_pandas(
            name=datasource_name
        ),
    )

    output("DATASOURCE_ACTION", datasource_action)

    implementation_records = []
    checkpoint_records = []

    for source, dataframe in source_frames.items():
        source_lower = source.lower()

        asset_name = (
            f"gx_source_quality_results_{source_lower}"
        )

        batch_name = f"{source_lower}_whole_dataframe"

        suite_name = (
            f"pharmacyos_{source_lower}_source_result_v1_suite"
        )

        validation_name = (
            f"pharmacyos_{source_lower}_source_result_v1_validation"
        )

        checkpoint_name = (
            f"pharmacyos_{source_lower}_source_result_v1_checkpoint"
        )

        output("SOURCE_START", source)

        # Data Asset.
        data_asset, asset_action = get_or_create(
            data_source.assets,
            asset_name,
            lambda: data_source.add_dataframe_asset(
                name=asset_name
            ),
        )

        # Whole DataFrame Batch Definition.
        batch_definition, batch_action = get_or_create(
            data_asset.batch_definitions,
            batch_name,
            lambda: data_asset.add_batch_definition_whole_dataframe(
                batch_name
            ),
        )

        # Seven integrity expectations.
        expectations = [
            gx.expectations.ExpectTableRowCountToBeBetween(
                min_value=1
            ),
            gx.expectations.ExpectColumnValuesToNotBeNull(
                column="check_name"
            ),
            gx.expectations.ExpectColumnValuesToBeUnique(
                column="check_name"
            ),
            gx.expectations.ExpectColumnValuesToNotBeNull(
                column="observed_value"
            ),
            gx.expectations.ExpectColumnValuesToBeInSet(
                column="check_status",
                value_set=["PASS", "REVIEW"],
            ),
            gx.expectations.ExpectColumnValuesToBeInSet(
                column="failure_status",
                value_set=["FAIL", "REVIEW"],
            ),
            gx.expectations.ExpectColumnValuesToBeInSet(
                column="source",
                value_set=[source],
            ),
        ]

        expected_types = Counter(
            type(item).__name__
            for item in expectations
        )

        # Expectation Suite.
        try:
            suite = context.suites.get(suite_name)
            suite_action = "REUSED"

            actual_types = Counter(
                type(item).__name__
                for item in suite.expectations
            )

            if actual_types != expected_types:
                raise RuntimeError(
                    f"Existing suite {suite_name} differs from "
                    "the expected versioned suite. It was not overwritten."
                )

        except Exception as exc:
            if isinstance(exc, RuntimeError):
                raise

            suite = gx.ExpectationSuite(
                name=suite_name
            )

            for expectation in expectations:
                suite.add_expectation(expectation)

            suite = context.suites.add(suite)
            suite_action = "CREATED"

        # Validation Definition.
        try:
            validation_definition = (
                context.validation_definitions.get(validation_name)
            )

            validation_action = "REUSED"

            existing_suite_name = (
                validation_definition.suite.name
            )

            if existing_suite_name != suite_name:
                raise RuntimeError(
                    f"Validation Definition {validation_name} "
                    "references an unexpected suite."
                )

        except Exception as exc:
            if isinstance(exc, RuntimeError):
                raise

            validation_definition = gx.ValidationDefinition(
                name=validation_name,
                data=batch_definition,
                suite=suite,
            )

            validation_definition = (
                context.validation_definitions.add(
                    validation_definition
                )
            )

            validation_action = "CREATED"

        # Checkpoint.
        try:
            checkpoint = context.checkpoints.get(
                checkpoint_name
            )

            checkpoint_action = "REUSED"

        except Exception:
            checkpoint = gx.Checkpoint(
                name=checkpoint_name,
                validation_definitions=[
                    validation_definition
                ],
                actions=[],
                result_format="SUMMARY",
            )

            checkpoint = context.checkpoints.add(
                checkpoint
            )

            checkpoint_action = "CREATED"

        # Execute against the in-memory result DataFrame.
        checkpoint_result = checkpoint.run(
            batch_parameters={
                "dataframe": dataframe
            }
        )

        success = get_validation_success(
            checkpoint_result
        )

        status = (
            "PASS"
            if success is True
            else (
                "FAIL"
                if success is False
                else "REVIEW"
            )
        )

        serialized_result = serialize_result(
            checkpoint_result
        )

        implementation_records.append(
            {
                "source": source,
                "source_result_rows": len(dataframe),
                "datasource_name": datasource_name,
                "asset_name": asset_name,
                "asset_action": asset_action,
                "batch_definition_name": batch_name,
                "batch_definition_action": batch_action,
                "suite_name": suite_name,
                "suite_action": suite_action,
                "expectation_count": len(suite.expectations),
                "validation_definition_name": validation_name,
                "validation_definition_action": validation_action,
                "checkpoint_name": checkpoint_name,
                "checkpoint_action": checkpoint_action,
                "checkpoint_status": status,
            }
        )

        checkpoint_records.append(
            {
                "source": source,
                "checkpoint_name": checkpoint_name,
                "checkpoint_status": status,
                "result": serialized_result,
            }
        )

        output(
            "SOURCE_CHECKPOINT_RESULT",
            f"{source} | {status} | suite={suite_action} "
            f"| validation={validation_action} "
            f"| checkpoint={checkpoint_action}",
        )

    # Save machine-readable execution evidence.
    with SUMMARY_CSV.open(
        "w",
        encoding="utf-8",
        newline="",
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(implementation_records[0].keys()),
        )
        writer.writeheader()
        writer.writerows(implementation_records)

    status_counts = Counter(
        row["checkpoint_status"]
        for row in implementation_records
    )

    overall_status = (
        "PASS"
        if len(implementation_records) == 5
        and status_counts.get("PASS", 0) == 5
        else (
            "FAIL"
            if status_counts.get("FAIL", 0) > 0
            else "REVIEW_REQUIRED"
        )
    )

    payload = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": sys.version.split()[0],
        "great_expectations_version": gx.__version__,
        "pandas_version": pd.__version__,
        "source_result_file": SOURCE_RESULT_CSV.name,
        "source_result_rows": len(source_rows),
        "datasource_name": datasource_name,
        "expectation_suite_count": 5,
        "validation_definition_count": 5,
        "checkpoint_count": 5,
        "expectations_per_suite": 7,
        "total_expectations": 35,
        "status_counts": dict(status_counts),
        "overall_status": overall_status,
        "thresholds_approved": False,
        "database_changes": False,
        "source_data_changes": False,
        "results": checkpoint_records,
    }

    with SUMMARY_JSON.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            payload,
            file,
            indent=2,
            ensure_ascii=True,
            default=str,
        )

    markdown = [
        "# PharmacyOS Great Expectations Source Result Checkpoints",
        "",
        f"Generated: {payload['generated_at_utc']}",
        "",
        "## Implementation",
        "",
        "- Source SQL result rows: 11",
        "- Source groups: 5",
        "- Expectation Suites: 5",
        "- Validation Definitions: 5",
        "- Checkpoints: 5",
        "- Expectations per suite: 7",
        "- Total expectations: 35",
        "",
        "## Checkpoint results",
        "",
        "| Source | Rows | Expectations | Status |",
        "|---|---:|---:|---|",
    ]

    for row in implementation_records:
        markdown.append(
            f"| {row['source']} "
            f"| {row['source_result_rows']} "
            f"| {row['expectation_count']} "
            f"| {row['checkpoint_status']} |"
        )

    markdown.extend(
        [
            "",
            f"## Overall status: {overall_status}",
            "",
            "## Scope limitation",
            "",
            "These Checkpoints validate the integrity of existing SQL "
            "source-check result records. They do not replace the SQL "
            "source checks, Soda contracts, or dbt model tests.",
            "",
            "The three batch-level controls remain a separate implementation task.",
            "",
            "Threshold approval: PENDING.",
            "PostgreSQL changes: NONE.",
            "Source data changes: NONE.",
            "",
        ]
    )

    SUMMARY_MD.write_text(
        "\n".join(markdown),
        encoding="utf-8",
    )

    output("CHECKPOINT_STATUS_COUNTS", dict(status_counts))
    output("OVERALL_STATUS", overall_status)
    output("SUMMARY_CSV", SUMMARY_CSV)
    output("SUMMARY_JSON", SUMMARY_JSON)
    output("SUMMARY_MD", SUMMARY_MD)
    output("DATABASE_CHANGES", "NONE")
    output("THRESHOLDS_APPROVED", False)


if __name__ == "__main__":
    main()
