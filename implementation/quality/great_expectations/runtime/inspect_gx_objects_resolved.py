
import os
import inspect
import json

from pathlib import Path
from dotenv import dotenv_values
from sqlalchemy.engine import URL

import great_expectations as gx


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
        "Missing database environment variables: "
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
    context_root_dir=str(CONTEXT_DIR)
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


def get_names(manager):
    if manager is None:
        return []

    all_method = getattr(
        manager,
        "all",
        None,
    )

    if callable(all_method):
        try:
            items = list(all_method())
        except Exception:
            items = []
    else:
        try:
            items = list(manager)
        except Exception:
            items = []

    names = []

    for item in items:
        if isinstance(item, str):
            names.append(item)
        else:
            name = getattr(item, "name", None)

            if name is None:
                name = getattr(item, "id", None)

            if name is not None:
                names.append(str(name))

    return sorted(set(names))


def get_object(manager, name):
    getter = getattr(
        manager,
        "get",
        None,
    )

    if callable(getter):
        try:
            return getter(name)
        except Exception:
            return None

    return None


def member_names(value):
    if value is None:
        return []

    if callable(value):
        try:
            value = value()
        except Exception:
            return []

    try:
        items = list(value)
    except Exception:
        return []

    output = []

    for item in items:
        if isinstance(item, str):
            output.append(item)
        else:
            name = getattr(item, "name", None)

            if name is None:
                name = getattr(item, "id", None)

            if name is not None:
                output.append(str(name))

    return output


def read_attribute(obj, name):
    try:
        value = getattr(obj, name, None)
    except Exception:
        return None

    if value is None:
        return None

    if isinstance(
        value,
        (str, int, float, bool),
    ):
        return value

    if hasattr(value, "name"):
        return getattr(value, "name", None)

    return type(value).__name__


result = {
    "gx_version": gx.__version__,
    "context_type": type(context).__name__,
    "data_sources": [],
    "suites": [],
    "validation_definitions": [],
    "checkpoints": [],
}


# ============================================================
# DATA SOURCES AND ASSETS
# ============================================================

data_source_manager = context.data_sources

data_source_names = get_names(
    data_source_manager
)

for name in data_source_names:

    datasource = get_object(
        data_source_manager,
        name,
    )

    record = {
        "name": name,
        "resolved": datasource is not None,
        "type": (
            type(datasource).__name__
            if datasource is not None
            else None
        ),
        "assets": [],
    }

    if datasource is not None:

        asset_manager = getattr(
            datasource,
            "assets",
            None,
        )

        asset_names = member_names(
            asset_manager
        )

        for asset_name in asset_names:

            asset = None

            if isinstance(asset_manager, list):
                asset = next(
                    (
                        item
                        for item in asset_manager
                        if getattr(item, "name", None) == asset_name
                    ),
                    None,
                )

            if asset is None:
                asset_getter = getattr(
                    asset_manager,
                    "get",
                    None,
                )

                if callable(asset_getter):
                    try:
                        asset = asset_getter(asset_name)
                    except Exception:
                        asset = None

            asset_record = {
                "name": asset_name,
                "resolved": asset is not None,
                "type": (
                    type(asset).__name__
                    if asset is not None
                    else None
                ),
                "batch_definitions": [],
            }

            if asset is not None:
                definitions = member_names(
                    getattr(
                        asset,
                        "batch_definitions",
                        None,
                    )
                )

                asset_record["batch_definitions"] = definitions

            record["assets"].append(
                asset_record
            )

    result["data_sources"].append(
        record
    )


# ============================================================
# EXPECTATION SUITES
# ============================================================

suite_manager = context.suites

for name in get_names(suite_manager):

    suite = get_object(
        suite_manager,
        name,
    )

    result["suites"].append({
        "name": name,
        "resolved": suite is not None,
        "expectation_count": (
            len(getattr(suite, "expectations", []) or [])
            if suite is not None
            else None
        ),
    })


# ============================================================
# VALIDATION DEFINITIONS
# ============================================================

validation_manager = context.validation_definitions

for name in get_names(validation_manager):

    definition = get_object(
        validation_manager,
        name,
    )

    record = {
        "name": name,
        "resolved": definition is not None,
        "run_signature": (
            safe_signature(definition, "run")
            if definition is not None
            else None
        ),
    }

    if definition is not None:

        batch_definition = getattr(
            definition,
            "data",
            None,
        )

        suite = getattr(
            definition,
            "suite",
            None,
        )

        record["batch_definition"] = (
            getattr(
                batch_definition,
                "name",
                None,
            )
            if batch_definition is not None
            else None
        )

        record["suite_name"] = (
            getattr(
                suite,
                "name",
                None,
            )
            if suite is not None
            else None
        )

    result["validation_definitions"].append(
        record
    )


# ============================================================
# CHECKPOINTS
# ============================================================

checkpoint_manager = context.checkpoints

for name in get_names(checkpoint_manager):

    checkpoint = get_object(
        checkpoint_manager,
        name,
    )

    record = {
        "name": name,
        "resolved": checkpoint is not None,
        "type": (
            type(checkpoint).__name__
            if checkpoint is not None
            else None
        ),
        "run_signature": (
            safe_signature(checkpoint, "run")
            if checkpoint is not None
            else None
        ),
        "validation_definition_names": [],
    }

    if checkpoint is not None:

        validation_definitions = getattr(
            checkpoint,
            "validation_definitions",
            None,
        )

        record["validation_definition_names"] = member_names(
            validation_definitions
        )

    result["checkpoints"].append(
        record
    )


print(json.dumps(result, indent=2))
