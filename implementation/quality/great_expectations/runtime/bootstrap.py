from pathlib import Path
from datetime import datetime, timezone
import json
import os
import sys

import great_expectations as gx
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text


PROJECT_ROOT = Path(__file__).resolve().parents[4]
IMPLEMENTATION_DIR = PROJECT_ROOT / "implementation"
QUALITY_DIR = IMPLEMENTATION_DIR / "quality"
GX_DIR = QUALITY_DIR / "great_expectations"

RESULTS_DIR = GX_DIR / "results"
ENV_PATH = PROJECT_ROOT / ".env"

CONNECTION_ENV = "PHARMACYOS_GX_POSTGRES_CONNECTION_STRING"
DATASOURCE_NAME = "pharmacyos_postgres"

PROBE_ASSET_NAME = "pharmacyos_readonly_connection_probe"
PROBE_BATCH_NAME = "readonly_connection_batch"
PROBE_SUITE_NAME = "pharmacyos_readonly_connection_suite"


def prepare_connection_string():
    if not ENV_PATH.exists():
        raise FileNotFoundError(
            f"Project environment file not found: {ENV_PATH}"
        )

    load_dotenv(ENV_PATH, override=True)

    required_variables = [
        "DB_HOST",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
    ]

    missing = [
        name
        for name in required_variables
        if not os.environ.get(name)
    ]

    if missing:
        raise RuntimeError(
            "Missing database environment variables: "
            + ", ".join(missing)
        )

    port = int(os.environ.get("DB_PORT", "5432"))

    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        host=os.environ["DB_HOST"],
        port=port,
        database=os.environ["DB_NAME"],
        query={
            "options": "-c default_transaction_read_only=on"
        },
    )

    connection_string = connection_url.render_as_string(
        hide_password=False
    )

    os.environ[CONNECTION_ENV] = connection_string

    return connection_url


def create_gx_context():
    prepare_connection_string()

    context = gx.get_context(
        mode="file",
        project_root_dir=str(QUALITY_DIR),
    )

    return context


def verify_readonly_connection(connection_url):
    connection_string = os.environ[CONNECTION_ENV]

    engine = create_engine(
        connection_string,
        pool_pre_ping=True,
        connect_args={"connect_timeout": 15},
    )

    try:
        with engine.connect() as connection:
            database_name = connection.execute(
                text("SELECT current_database()")
            ).scalar_one()

            transaction_read_only = connection.execute(
                text("SHOW transaction_read_only")
            ).scalar_one()

            default_transaction_read_only = connection.execute(
                text("SHOW default_transaction_read_only")
            ).scalar_one()

            if database_name != "pharmacyos":
                raise RuntimeError(
                    f"Unexpected database: {database_name}"
                )

            if str(transaction_read_only).lower() != "on":
                raise RuntimeError(
                    "The database transaction is not read-only."
                )

            if str(default_transaction_read_only).lower() != "on":
                raise RuntimeError(
                    "The default database transaction mode is not read-only."
                )

            return {
                "database": database_name,
                "transaction_read_only": str(transaction_read_only),
                "default_transaction_read_only": str(
                    default_transaction_read_only
                ),
            }

    finally:
        engine.dispose()


def get_or_create_datasource(context):
    existing_sources = context.data_sources.all()

    if DATASOURCE_NAME in existing_sources:
        return context.data_sources.get(DATASOURCE_NAME), False

    datasource = context.data_sources.add_postgres(
        name=DATASOURCE_NAME,
        connection_string="${" + CONNECTION_ENV + "}",
    )

    return datasource, True


def get_or_create_probe_asset(datasource):
    query = (
        "SELECT "
        "current_database() AS database_name, "
        "current_setting('transaction_read_only') "
        "AS transaction_read_only"
    )

    try:
        asset = datasource.get_asset(PROBE_ASSET_NAME)
        return asset, False

    except LookupError:
        asset = datasource.add_query_asset(
            name=PROBE_ASSET_NAME,
            query=query,
        )
        return asset, True



def get_or_create_batch_definition(asset):
    try:
        return asset.get_batch_definition(PROBE_BATCH_NAME), False

    except KeyError:
        batch_definition = asset.add_batch_definition_whole_table(
            PROBE_BATCH_NAME
        )
        return batch_definition, True


def get_or_create_suite(context):
    existing_suites = {
        suite.name: suite
        for suite in context.suites.all()
    }

    if PROBE_SUITE_NAME in existing_suites:
        return existing_suites[PROBE_SUITE_NAME], False

    suite = gx.ExpectationSuite(
        name=PROBE_SUITE_NAME,
        expectations=[
            gx.expectations.ExpectColumnValuesToBeInSet(
                column="database_name",
                value_set=["pharmacyos"],
            ),
            gx.expectations.ExpectColumnValuesToBeInSet(
                column="transaction_read_only",
                value_set=["on"],
            ),
        ],
    )

    suite = context.suites.add(suite)
    return suite, True



def main():
    print("=" * 72)
    print("PHARMACYOS GREAT EXPECTATIONS BOOTSTRAP")
    print("=" * 72)

    connection_url = prepare_connection_string()

    print("GX_VERSION:", gx.__version__)
    print("DATABASE_TARGET:", connection_url.database)
    print("CREDENTIALS_PRINTED: False")

    print("\nREAD-ONLY CONNECTION TEST")

    connection_result = verify_readonly_connection(
        connection_url
    )

    for name, value in connection_result.items():
        print(f"{name}: {value}")

    print("POSTGRESQL_CONNECTION: PASS")

    print("\nFILE DATA CONTEXT")

    context = gx.get_context(
        mode="file",
        project_root_dir=str(QUALITY_DIR),
    )

    if type(context).__name__ != "FileDataContext":
        raise RuntimeError(
            f"Unexpected Data Context type: {type(context).__name__}"
        )

    print("CONTEXT_TYPE:", type(context).__name__)
    print("CONTEXT: PASS")

    print("\nPOSTGRESQL DATA SOURCE")

    datasource, datasource_created = get_or_create_datasource(
        context
    )

    print("DATASOURCE_NAME:", datasource.name)
    print("DATASOURCE_CREATED:", datasource_created)
    print("DATASOURCE: PASS")

    print("\nCONNECTION PROBE DATA ASSET")

    asset, asset_created = get_or_create_probe_asset(
        datasource
    )

    batch_definition, batch_definition_created = (
        get_or_create_batch_definition(asset)
    )

    print("ASSET_NAME:", asset.name)
    print("ASSET_CREATED:", asset_created)
    print("BATCH_DEFINITION_CREATED:", batch_definition_created)

    batch = batch_definition.get_batch()

    print("GX_BATCH_RETRIEVAL: PASS")

    print("\nREAD-ONLY EXPECTATION SUITE")

    suite, suite_created = get_or_create_suite(context)

    print("SUITE_NAME:", suite.name)
    print("SUITE_CREATED:", suite_created)
    print("EXPECTATION_COUNT:", len(suite.expectations))

    validation_result = batch.validate(suite)

    if isinstance(validation_result, dict):
        validation_success = bool(
            validation_result.get("success")
        )
        result_payload = validation_result
    else:
        validation_success = bool(
            validation_result.success
        )

        if hasattr(validation_result, "to_json_dict"):
            result_payload = validation_result.to_json_dict()
        else:
            result_payload = {
                "success": validation_success,
                "result": str(validation_result),
            }

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%d_%H%M%S"
    )

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    result_path = (
        RESULTS_DIR
        / f"GX_CONNECTION_SMOKE_{timestamp}.json"
    )

    result_path.write_text(
        json.dumps(
            result_payload,
            ensure_ascii=False,
            indent=2,
            default=str,
        ),
        encoding="utf-8",
    )

    print("VALIDATION_SUCCESS:", validation_success)
    print("VALIDATION_RESULT:", result_path)

    if not validation_success:
        raise RuntimeError(
            "GX read-only connection validation failed."
        )

    config_files = list(
        QUALITY_DIR.rglob("great_expectations.yml")
    )

    if not config_files:
        raise RuntimeError(
            "File Data Context configuration file was not found."
        )

    config_path = config_files[0]
    config_content = config_path.read_text(
        encoding="utf-8",
        errors="replace",
    )

    password = os.environ.get("DB_PASSWORD", "")

    if password and password in config_content:
        raise RuntimeError(
            "A database secret was detected in the GX configuration file."
        )

    placeholder_present = (
        "${" + CONNECTION_ENV + "}"
    ) in config_content

    print("\nCONFIGURATION SECURITY")
    print("CONFIG_FILE:", config_path)
    print("ENVIRONMENT_VARIABLE_REFERENCE:", placeholder_present)
    print("PASSWORD_STORED_IN_YAML: False")

    if not placeholder_present:
        print(
            "WARNING: Inspect the datasource configuration "
            "for credential substitution."
        )

    print("\n" + "=" * 72)
    print("GX BOOTSTRAP SUMMARY")
    print("=" * 72)

    print("FILE_DATA_CONTEXT: PASS")
    print("POSTGRESQL_DATASOURCE: PASS")
    print("READ_ONLY_DATABASE_SESSION: PASS")
    print("GX_BATCH: PASS")
    print("EXPECTATION_SUITE: PASS")
    print("READ_ONLY_SMOKE_VALIDATION: PASS")

    print("DATABASE_MODIFIED: False")
    print("MIGRATIONS_EXECUTED: False")
    print("SOURCE_DATA_MODIFIED: False")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
