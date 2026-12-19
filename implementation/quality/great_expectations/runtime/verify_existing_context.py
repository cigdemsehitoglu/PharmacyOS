from pathlib import Path
import json
import os

import great_expectations as gx
from dotenv import load_dotenv
from sqlalchemy import URL

ROOT = Path("E:/Projects/pharmacy-management-system")

ENV_PATH = ROOT / ".env"
CONTEXT_DIR = ROOT / "implementation" / "quality" / "gx"
COMPONENT_DIR = ROOT / "implementation" / "quality" / "great_expectations"
RESULTS_DIR = COMPONENT_DIR / "results"

CONNECTION_ENV = "PHARMACYOS_GX_POSTGRES_CONNECTION_STRING"

load_dotenv(ENV_PATH, override=True)

required = ["DB_HOST", "DB_NAME", "DB_USER", "DB_PASSWORD"]
missing = [key for key in required if not os.environ.get(key)]

if missing:
    raise RuntimeError("Missing environment variables: " + ", ".join(missing))

url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    host=os.environ["DB_HOST"],
    port=int(os.environ.get("DB_PORT", "5432")),
    database=os.environ["DB_NAME"],
    query={"options": "-c default_transaction_read_only=on"},
)

os.environ[CONNECTION_ENV] = url.render_as_string(hide_password=False)

config_path = CONTEXT_DIR / "great_expectations.yml"

if not config_path.is_file():
    raise FileNotFoundError(config_path)

context = gx.get_context(context_root_dir=str(CONTEXT_DIR))

if type(context).__name__ != "FileDataContext":
    raise RuntimeError("Existing context is not a FileDataContext.")

datasource = context.data_sources.get("pharmacyos_postgres")

asset = datasource.get_asset(
    "pharmacyos_readonly_connection_probe"
)

batch_definition = asset.get_batch_definition(
    "readonly_connection_batch"
)

suites = {
    suite.name: suite
    for suite in context.suites.all()
}

suite = suites.get("pharmacyos_readonly_connection_suite")

if suite is None:
    raise RuntimeError("Persisted smoke expectation suite not found.")

validation_files = sorted(
    RESULTS_DIR.glob("GX_CONNECTION_SMOKE_*.json"),
    key=lambda path: path.stat().st_mtime,
    reverse=True,
)

if not validation_files:
    raise FileNotFoundError("GX smoke validation result not found.")

validation_path = validation_files[0]
validation_data = json.loads(
    validation_path.read_text(encoding="utf-8")
)

validation_success = validation_data.get("success")

if validation_success is not True:
    raise RuntimeError("Saved GX smoke validation did not pass.")

config_text = config_path.read_text(encoding="utf-8")
password = os.environ["DB_PASSWORD"]

if password and password in config_text:
    raise RuntimeError("A database password was found in the GX configuration.")

print("GX_VERSION:", gx.__version__)
print("CONTEXT_TYPE:", type(context).__name__)
print("CONTEXT_CONFIG_EXISTS:", config_path.is_file())
print("DATASOURCE_PERSISTED:", datasource.name)
print("ASSET_PERSISTED:", asset.name)
print("BATCH_DEFINITION_PERSISTED:", batch_definition.name)
print("EXPECTATION_SUITE_PERSISTED:", suite.name)
print("EXPECTATION_COUNT:", len(suite.expectations))
print("SAVED_SMOKE_VALIDATION:", validation_success)
print("CONFIG_PASSWORD_LEAK: False")
print("VALIDATION_RESULT:", validation_path)
print("PERSISTED_CONTEXT_STATUS: PASS")