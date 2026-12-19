
from datetime import datetime, timezone
from pathlib import Path
import csv
import json

from sqlalchemy import create_engine, text

import great_expectations as gx

from bootstrap import (
    CONNECTION_ENV,
    DATASOURCE_NAME,
    RESULTS_DIR,
    create_gx_context,
    get_or_create_datasource,
    verify_readonly_connection,
    prepare_connection_string,
)


PROJECT_ROOT = Path(__file__).resolve().parents[4]

ASSET_NAME = "pharmacyos_source_quality_v1"
BATCH_NAME = "source_quality_batch_v1"
SUITE_NAME = "pharmacyos_source_quality_v1_suite"


SOURCE_QUALITY_QUERY = """
SELECT
    check_name,
    failure_status,
    observed_value,
    check_status
FROM (
    WITH checks AS (
    SELECT
        'PRODUCT_ID_NULL' AS check_name,
        'FAIL' AS failure_status,
        COUNT(*)::bigint AS observed_value,
        CASE
            WHEN COUNT(*) = 0 THEN 'PASS'
            ELSE 'FAIL'
        END AS check_status
    FROM public.products
    WHERE product_id IS NULL

    UNION ALL

    SELECT
        'PRODUCT_ID_DUPLICATES',
        'FAIL',
        COUNT(*)::bigint,
        CASE
            WHEN COUNT(*) = 0 THEN 'PASS'
            ELSE 'FAIL'
        END
    FROM (
        SELECT product_id
        FROM public.products
        GROUP BY product_id
        HAVING COUNT(*) > 1
    ) duplicates

    UNION ALL

    SELECT
        'PACKAGE_PRODUCT_ORPHANS',
        'FAIL',
        COUNT(*)::bigint,
        CASE
            WHEN COUNT(*) = 0 THEN 'PASS'
            ELSE 'FAIL'
        END
    FROM public.product_packages pp
    LEFT JOIN public.products p
        ON p.product_id = pp.product_id
    WHERE p.product_id IS NULL

    UNION ALL

    SELECT
        'DAILYMED_MISSING_TITLES',
        'REVIEW',
        COUNT(*)::bigint,
        CASE
            WHEN COUNT(*) = 0 THEN 'PASS'
            ELSE 'REVIEW'
        END
    FROM public.dailymed_labels
    WHERE title IS NULL OR BTRIM(title) = ''

    UNION ALL

    SELECT
        'DAILYMED_LABEL_PRODUCT_NULL_KEYS',
        'FAIL',
        COUNT(*)::bigint,
        CASE
            WHEN COUNT(*) = 0 THEN 'PASS'
            ELSE 'FAIL'
        END
    FROM public.dailymed_label_products
    WHERE label_product_id IS NULL
       OR set_id IS NULL
       OR product_id IS NULL

    UNION ALL

    SELECT
        'NPPES_NPI_NULL_KEYS',
        'FAIL',
        COUNT(*)::bigint,
        CASE
            WHEN COUNT(*) = 0 THEN 'PASS'
            ELSE 'FAIL'
        END
    FROM public.nppes_providers
    WHERE npi IS NULL OR BTRIM(npi) = ''

    UNION ALL

    SELECT
        'NPPES_NPI_DUPLICATES',
        'FAIL',
        COUNT(*)::bigint,
        CASE
            WHEN COUNT(*) = 0 THEN 'PASS'
            ELSE 'FAIL'
        END
    FROM (
        SELECT npi
        FROM public.nppes_providers
        GROUP BY npi
        HAVING COUNT(*) > 1
    ) duplicates

    UNION ALL

    SELECT
        'RXNORM_CONCEPT_NULL_KEYS',
        'FAIL',
        COUNT(*)::bigint,
        CASE
            WHEN COUNT(*) = 0 THEN 'PASS'
            ELSE 'FAIL'
        END
    FROM public.rxnorm_concepts
    WHERE rxcui IS NULL OR BTRIM(rxcui) = ''

    UNION ALL

    SELECT
        'RXNORM_CROSSWALK_MISSING_NORMALIZED_NDC',
        'REVIEW',
        COUNT(*)::bigint,
        CASE
            WHEN COUNT(*) = 0 THEN 'PASS'
            ELSE 'REVIEW'
        END
    FROM public.rxnorm_ndc_crosswalk
    WHERE ndc_normalized IS NULL

    UNION ALL

    SELECT
        'RXCLASS_MISSING_SAMPLE_SCOPE',
        'FAIL',
        COUNT(*)::bigint,
        CASE
            WHEN COUNT(*) = 0 THEN 'PASS'
            ELSE 'FAIL'
        END
    FROM public.rxclass_memberships
    WHERE sample_scope IS NULL
       OR BTRIM(sample_scope) = ''

    UNION ALL

    SELECT
        'RXCLASS_MISSING_VERSION_STATUS',
        'FAIL',
        COUNT(*)::bigint,
        CASE
            WHEN COUNT(*) = 0 THEN 'PASS'
            ELSE 'FAIL'
        END
    FROM public.rxclass_memberships
    WHERE version_status IS NULL
       OR BTRIM(version_status) = ''
)

    SELECT
        check_name,
        failure_status,
        observed_value,
        check_status
    FROM checks
) AS source_quality_checks
ORDER BY check_name
"""


def get_or_create_quality_asset(datasource):
    try:
        return datasource.get_asset(ASSET_NAME), False
    except LookupError:
        asset = datasource.add_query_asset(
            name=ASSET_NAME,
            query=SOURCE_QUALITY_QUERY,
        )
        return asset, True


def get_or_create_quality_batch(asset):
    try:
        return asset.get_batch_definition(BATCH_NAME), False
    except KeyError:
        batch_definition = asset.add_batch_definition_whole_table(
            BATCH_NAME
        )
        return batch_definition, True


def get_or_create_quality_suite(context):
    existing = {
        suite.name: suite
        for suite in context.suites.all()
    }

    if SUITE_NAME in existing:
        return existing[SUITE_NAME], False

    suite = gx.ExpectationSuite(
        name=SUITE_NAME,
        expectations=[
            gx.expectations.ExpectColumnValuesToBeInSet(
                column="check_status",
                value_set=["PASS", "REVIEW"],
            )
        ],
    )

    return context.suites.add(suite), True


def serialize_result(validation_result):
    if isinstance(validation_result, dict):
        return validation_result

    if hasattr(validation_result, "to_json_dict"):
        return validation_result.to_json_dict()

    return {
        "success": bool(validation_result.success),
        "result": str(validation_result),
    }



# SOURCE_QUALITY_REPORTS_V1

def collect_and_write_source_quality_reports(connection_url, timestamp):
    engine = create_engine(connection_url)

    try:
        with engine.connect() as connection:
            readonly = connection.execute(
                text("SHOW transaction_read_only")
            ).scalar_one()

            if str(readonly).lower() != "on":
                raise RuntimeError(
                    "Source quality reporting requires a read-only transaction."
                )

            rows = [
                dict(row)
                for row in connection.execute(
                    text(SOURCE_QUALITY_QUERY)
                ).mappings().all()
            ]
    finally:
        engine.dispose()

    required_columns = {
        "check_name",
        "failure_status",
        "observed_value",
        "check_status",
    }

    if not rows:
        raise RuntimeError("Source quality query returned no checks.")

    if not required_columns.issubset(rows[0].keys()):
        raise RuntimeError("Source quality query returned an unexpected schema.")

    status_counts = {
        status: sum(
            1 for row in rows
            if str(row["check_status"]).upper() == status
        )
        for status in ("PASS", "REVIEW", "FAIL")
    }

    csv_path = RESULTS_DIR / f"GX_SOURCE_QUALITY_CHECKS_{timestamp}.csv"
    json_path = RESULTS_DIR / f"GX_SOURCE_QUALITY_CHECKS_{timestamp}.json"
    markdown_path = RESULTS_DIR / f"GX_SOURCE_QUALITY_CHECKS_{timestamp}.md"

    columns = [
        "check_name",
        "failure_status",
        "observed_value",
        "check_status",
    ]

    with csv_path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)

    json_path.write_text(
        json.dumps(
            {
                "check_count": len(rows),
                "status_counts": status_counts,
                "checks": rows,
            },
            indent=2,
            ensure_ascii=False,
            default=str,
        ),
        encoding="utf-8",
    )

    lines = [
        "# PharmacyOS Source Quality Check Report",
        "",
        f"- Generated at (UTC): {timestamp}",
        f"- Total checks: {len(rows)}",
        f"- PASS: {status_counts['PASS']}",
        f"- REVIEW: {status_counts['REVIEW']}",
        f"- FAIL: {status_counts['FAIL']}",
        "",
        "| Check | Failure Status | Observed Value | Result |",
        "|---|---|---|---|",
    ]

    for row in rows:
        values = [
            str(row.get(column, "")).replace("|", "\\|").replace("\n", " ")
            for column in columns
        ]
        lines.append("| " + " | ".join(values) + " |")

    markdown_path.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    return {
        "count": len(rows),
        "status_counts": status_counts,
        "csv_path": csv_path,
        "json_path": json_path,
        "markdown_path": markdown_path,
    }


def main():
    print("=" * 72)
    print("PHARMACYOS SOURCE QUALITY VALIDATION")
    print("=" * 72)

    connection_url = prepare_connection_string()

    connection_result = verify_readonly_connection(
        connection_url
    )

    if connection_result["database"] != "pharmacyos":
        raise RuntimeError("Unexpected database target.")

    context = create_gx_context()

    datasource, datasource_created = get_or_create_datasource(
        context
    )

    if datasource.name != DATASOURCE_NAME:
        raise RuntimeError("Unexpected GX datasource.")

    asset, asset_created = get_or_create_quality_asset(
        datasource
    )

    batch_definition, batch_created = get_or_create_quality_batch(
        asset
    )

    suite, suite_created = get_or_create_quality_suite(context)

    print("DATASOURCE_CREATED:", datasource_created)
    print("ASSET_CREATED:", asset_created)
    print("BATCH_DEFINITION_CREATED:", batch_created)
    print("SUITE_CREATED:", suite_created)

    batch = batch_definition.get_batch()
    validation_result = batch.validate(suite)
    payload = serialize_result(validation_result)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%d_%H%M%S"
    )

    report = collect_and_write_source_quality_reports(
        connection_url,
        timestamp,
    )

    print("SOURCE_CHECK_COUNT:", report["count"])
    print("SOURCE_CHECK_STATUS_COUNTS:", report["status_counts"])
    print("SOURCE_CHECK_CSV:", report["csv_path"])
    print("SOURCE_CHECK_JSON:", report["json_path"])
    print("SOURCE_CHECK_MARKDOWN:", report["markdown_path"])

    if report["status_counts"]["FAIL"] > 0:
        raise RuntimeError(
            "Source quality checks contain FAIL results. Inspect the reports."
        )

    result_path = (
        RESULTS_DIR
        / f"GX_SOURCE_QUALITY_{timestamp}.json"
    )

    result_path.write_text(
        json.dumps(
            payload,
            indent=2,
            ensure_ascii=False,
            default=str,
        ),
        encoding="utf-8",
    )

    print("VALIDATION_SUCCESS:", payload.get("success"))
    print("VALIDATION_RESULT:", result_path)
    print("DATABASE_MODIFIED: False")
    print("SOURCE_DATA_MODIFIED: False")

    if not payload.get("success"):
        raise RuntimeError(
            "Source quality validation failed. Inspect the JSON result."
        )

    print("SOURCE_QUALITY_VALIDATION: PASS")


if __name__ == "__main__":
    raise SystemExit(main())
