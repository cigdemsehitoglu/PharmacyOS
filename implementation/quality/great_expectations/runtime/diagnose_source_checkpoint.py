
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

values = dotenv_values(ROOT / ".env")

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
        ROOT / "implementation" / "quality" / "gx"
    )
)


def show_signature(label, obj):
    try:
        print(
            label,
            inspect.signature(obj),
        )
    except Exception as exc:
        print(
            label,
            "SIGNATURE_UNAVAILABLE",
            type(exc).__name__,
        )


print("GX_VERSION:", gx.__version__)

print("\nCHECKPOINT API")

checkpoint_class = gx.Checkpoint
show_signature(
    "Checkpoint.run",
    checkpoint_class.run,
)

print("\nFDA CHECKPOINT")

checkpoint_name = (
    "pharmacyos_fda_source_result_v1_checkpoint"
)

checkpoint = context.checkpoints.get(
    checkpoint_name
)

print("NAME:", checkpoint.name)
print("TYPE:", type(checkpoint).__name__)

show_signature(
    "FDA_CHECKPOINT.run",
    checkpoint.run,
)

definitions = getattr(
    checkpoint,
    "validation_definitions",
    None,
)

if callable(definitions):
    definitions = definitions()

try:
    definitions = list(definitions)
except Exception:
    definitions = []

print(
    "CHECKPOINT_VALIDATION_DEFINITION_COUNT:",
    len(definitions),
)

for definition in definitions:

    print("\nVALIDATION:")
    print(
        "NAME:",
        getattr(definition, "name", None),
    )

    data = getattr(
        definition,
        "data",
        None,
    )

    suite = getattr(
        definition,
        "suite",
        None,
    )

    print(
        "DATA_OBJECT_TYPE:",
        type(data).__name__ if data is not None else None,
    )

    print(
        "BATCH_DEFINITION_NAME:",
        getattr(data, "name", None),
    )

    print(
        "SUITE_NAME:",
        getattr(suite, "name", None),
    )

    print(
        "SUITE_EXPECTATION_COUNT:",
        len(getattr(suite, "expectations", []) or []),
    )

    show_signature(
        "ValidationDefinition.run",
        definition.run,
    )

    if data is not None:
        show_signature(
            "BatchDefinition.get_batch",
            data.get_batch,
        )

        asset = getattr(data, "data_asset", None)

        print(
            "DATA_ASSET_TYPE:",
            type(asset).__name__ if asset is not None else None,
        )

        print(
            "DATA_ASSET_NAME:",
            getattr(asset, "name", None),
        )


print("\nFDA CHECKPOINT API INSPECTION COMPLETE")
