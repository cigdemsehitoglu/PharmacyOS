
import os
from pathlib import Path

import great_expectations as gx
from dotenv import dotenv_values
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

ROOT = Path(__file__).resolve().parents[4]

ENV_FILE = ROOT / ".env"
CONTEXT_DIR = (
    ROOT
    / "implementation"
    / "quality"
    / "gx"
)

VARIABLE_NAME = (
    "PHARMACYOS_GX_POSTGRES_CONNECTION_STRING"
)

print("GX_VERSION:", gx.__version__)
print("ENV_FILE_EXISTS:", ENV_FILE.exists())

if not ENV_FILE.exists():
    raise RuntimeError("Project .env file was not found.")

env_values = dotenv_values(ENV_FILE)

required_keys = [
    "DB_HOST",
    "DB_PORT",
    "DB_NAME",
    "DB_USER",
]

missing_keys = [
    key
    for key in required_keys
    if not env_values.get(key)
]

print("\nDATABASE ENVIRONMENT AUDIT")

for key in required_keys:
    print(
        key + "_AVAILABLE:",
        bool(env_values.get(key)),
    )

print(
    "DB_PASSWORD_AVAILABLE:",
    bool(env_values.get("DB_PASSWORD")),
)

if missing_keys:
    raise RuntimeError(
        "Missing required database keys: "
        + ", ".join(missing_keys)
    )

try:
    port = int(env_values["DB_PORT"])
except (TypeError, ValueError):
    raise RuntimeError(
        "DB_PORT must contain a valid integer."
    )

try:
    import psycopg2
    drivername = "postgresql+psycopg2"
    driver_version = psycopg2.__version__
except ImportError:
    try:
        import psycopg
        drivername = "postgresql+psycopg"
        driver_version = psycopg.__version__
    except ImportError:
        raise RuntimeError(
            "Neither psycopg2 nor psycopg is installed "
            "in the isolated GX environment."
        )

print("DATABASE_DRIVER:", drivername)
print("DATABASE_DRIVER_AVAILABLE:", True)

connection_url = URL.create(
    drivername=drivername,
    username=env_values["DB_USER"],
    password=env_values.get("DB_PASSWORD"),
    host=env_values["DB_HOST"],
    port=port,
    database=env_values["DB_NAME"],
    query={
        "options": "-c default_transaction_read_only=on"
    },
)

# Keep the connection string in this subprocess only.
os.environ[VARIABLE_NAME] = connection_url.render_as_string(
    hide_password=False
)

print("\nNATIVE SQLALCHEMY READ-ONLY TEST")

native_engine = create_engine(
    connection_url,
    pool_pre_ping=True,
)

try:
    with native_engine.connect() as connection:
        transaction_read_only = connection.execute(
            text("SHOW transaction_read_only")
        ).scalar()

        default_transaction_read_only = connection.execute(
            text("SHOW default_transaction_read_only")
        ).scalar()

    print(
        "TRANSACTION_READ_ONLY:",
        transaction_read_only,
    )
    print(
        "DEFAULT_TRANSACTION_READ_ONLY:",
        default_transaction_read_only,
    )

    if str(transaction_read_only).lower() != "on":
        raise RuntimeError(
            "Native connection is not transaction read-only."
        )

    if str(default_transaction_read_only).lower() != "on":
        raise RuntimeError(
            "Native connection default is not read-only."
        )

    print("NATIVE_READ_ONLY_STATUS: PASS")

finally:
    native_engine.dispose()


print("\nGREAT EXPECTATIONS DATA SOURCE TEST")

context = gx.get_context(
    context_root_dir=str(CONTEXT_DIR)
)

datasource = context.data_sources.get(
    "pharmacyos_postgres"
)

print("DATASOURCE_NAME:", datasource.name)
print(
    "DATASOURCE_TYPE:",
    type(datasource).__name__,
)

execution_engine = datasource.get_execution_engine()

sqlalchemy_engine = getattr(
    execution_engine,
    "engine",
    None,
)

if sqlalchemy_engine is None:
    raise RuntimeError(
        "GX SQLAlchemy engine was not exposed."
    )

with sqlalchemy_engine.connect() as connection:
    gx_transaction_read_only = connection.execute(
        text("SHOW transaction_read_only")
    ).scalar()

    gx_default_transaction_read_only = connection.execute(
        text("SHOW default_transaction_read_only")
    ).scalar()

print(
    "GX_TRANSACTION_READ_ONLY:",
    gx_transaction_read_only,
)
print(
    "GX_DEFAULT_TRANSACTION_READ_ONLY:",
    gx_default_transaction_read_only,
)

if str(gx_transaction_read_only).lower() != "on":
    raise RuntimeError(
        "GX connection is not transaction read-only."
    )

if str(gx_default_transaction_read_only).lower() != "on":
    raise RuntimeError(
        "GX connection default is not read-only."
    )

print("GX_READ_ONLY_STATUS: PASS")
print("GX_POSTGRES_READ_ONLY_VERIFICATION: PASS")
