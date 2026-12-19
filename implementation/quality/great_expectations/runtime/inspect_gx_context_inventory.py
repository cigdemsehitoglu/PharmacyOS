
import os
import json
import inspect
from pathlib import Path

from dotenv import load_dotenv, dotenv_values
from sqlalchemy.engine import URL

ROOT = Path(
    r"E:\Projects\pharmacy-management-system"
)

ENV_FILE = ROOT / ".env"

values = dotenv_values(ENV_FILE)

required = [
    "DB_HOST",
    "DB_PORT",
    "DB_NAME",
    "DB_USER",
    "DB_PASSWORD",
]

missing = [
    key
    for key in required
    if not values.get(key)
]

if missing:
    raise RuntimeError(
        "Missing database variables: "
        + ", ".join(missing)
    )

load_dotenv(
    ENV_FILE,
    override=False,
)

# Supply the GX substitution in this process only.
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

import great_expectations as gx

CONTEXT_DIR = (
    ROOT
    / "implementation"
    / "quality"
    / "gx"
)

context = gx.get_context(
    context_root_dir=str(CONTEXT_DIR)
)


def manager_items(manager):
    if manager is None:
        return []

    all_method = getattr(
        manager,
        "all",
        None,
    )

    if callable(all_method):
        try:
            return list(all_method())
        except Exception:
            pass

    try:
        return list(manager)
    except Exception:
        return []


def object_name(item):
    return (
        getattr(item, "name", None)
        or getattr(item, "id", None)
        or type(item).__name__
    )


def safe_signature(obj, method_name):
    method = getattr(
        obj,
        method_name,
        None,
    )

    if method is None:
        return None

    try:
        return str(
            inspect.signature(method)
        )
    except Exception:
        return "AVAILABLE"


result = {
    "gx_version": gx.__version__,
    "context_type": type(context).__name__,
    "data_sources": [],
    "suites": [],
    "validation_definitions": [],
    "checkpoints": [],
}

# Data sources and existing assets.
data_sources = manager_items(
    getattr(context, "data_sources", None)
)

for datasource in data_sources:

    datasource_record = {
        "name": object_name(datasource),
        "type": type(datasource).__name__,
        "assets": [],
    }

    assets = getattr(
        datasource,
        "assets",
        [],
    )

    if callable(assets):
        try:
            assets = assets()
        except Exception:
            assets = []

    try:
        assets = list(assets)
    except Exception:
        assets = []

    for asset in assets:

        asset_record = {
            "name": object_name(asset),
            "type": type(asset).__name__,
            "batch_definitions": [],
        }

        definitions = getattr(
            asset,
            "batch_definitions",
            [],
        )

        if callable(definitions):
            try:
                definitions = definitions()
            except Exception:
                definitions = []

        try:
            definitions = list(definitions)
        except Exception:
            definitions = []

        for definition in definitions:
            asset_record["batch_definitions"].append(
                object_name(definition)
            )

        datasource_record["assets"].append(
            asset_record
        )

    result["data_sources"].append(
        datasource_record
    )


# Expectation Suites.
for suite in manager_items(
    getattr(context, "suites", None)
):
    result["suites"].append({
        "name": object_name(suite),
        "expectation_count": len(
            getattr(suite, "expectations", []) or []
        ),
    })


# Validation Definitions.
for definition in manager_items(
    getattr(context, "validation_definitions", None)
):
    result["validation_definitions"].append({
        "name": object_name(definition),
        "signature": safe_signature(
            definition,
            "run",
        ),
    })


# Checkpoints.
for checkpoint in manager_items(
    getattr(context, "checkpoints", None)
):
    result["checkpoints"].append({
        "name": object_name(checkpoint),
        "type": type(checkpoint).__name__,
        "signature": safe_signature(
            checkpoint,
            "run",
        ),
    })


print(json.dumps(result, indent=2))
