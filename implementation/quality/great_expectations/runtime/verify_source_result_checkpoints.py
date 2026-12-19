
import json
import sys
from pathlib import Path

import great_expectations as gx


project_root = Path(sys.argv[1]).resolve()

context_dir = (
    project_root
    / "implementation"
    / "quality"
    / "gx"
)

context = gx.get_context(
    context_root_dir=str(context_dir)
)


def find_named(collection, object_name):
    """
    Find a named GX object in either a manager or a list.
    GX context collections may expose list-based access.
    """

    if hasattr(collection, "get") and callable(collection.get):
        try:
            item = collection.get(object_name)

            if item is not None:
                return item
        except Exception:
            pass

    if isinstance(collection, dict):
        if object_name in collection:
            return collection[object_name]

    try:
        items = list(collection)
    except TypeError:
        items = []

    for item in items:
        item_name = getattr(item, "name", None)

        if item_name == object_name:
            return item

        if isinstance(item, dict):
            if item.get("name") == object_name:
                return item

    available_names = [
        getattr(item, "name", None)
        for item in items
    ]

    raise KeyError(
        f"Object {object_name!r} not found. "
        f"Available names: {available_names}"
    )


datasource_name = "pharmacyos_gx_source_results_pandas"

data_source = find_named(
    context.data_sources,
    datasource_name,
)

expected_sources = [
    "FDA",
    "DAILYMED",
    "NPPES",
    "RXCLASS",
    "RXNORM",
]

verified = []

for source in expected_sources:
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

    # Data Asset collection can be list-based.
    asset = find_named(
        data_source.assets,
        asset_name,
    )

    # Batch Definition collection is handled the same way.
    batch_definition = find_named(
        asset.batch_definitions,
        batch_name,
    )

    suite = find_named(
        context.suites,
        suite_name,
    )

    validation_definition = find_named(
        context.validation_definitions,
        validation_name,
    )

    checkpoint = find_named(
        context.checkpoints,
        checkpoint_name,
    )

    expectation_count = len(suite.expectations)

    if expectation_count != 7:
        raise RuntimeError(
            f"{source}: expected 7 expectations, "
            f"found {expectation_count}"
        )

    validation_suite = validation_definition.suite
    validation_suite_name = getattr(
        validation_suite,
        "name",
        None,
    )

    if validation_suite_name != suite_name:
        raise RuntimeError(
            f"{source}: Validation Definition references "
            f"unexpected suite {validation_suite_name!r}"
        )

    verified.append(
        {
            "source": source,
            "asset_name": asset_name,
            "batch_definition_name": batch_name,
            "suite_name": suite_name,
            "expectation_count": expectation_count,
            "validation_definition_name": validation_name,
            "validation_suite_reference": validation_suite_name,
            "checkpoint_name": checkpoint.name,
            "objects_verified": True,
        }
    )


print("GX_VERSION:", gx.__version__)
print("CONTEXT_TYPE:", type(context).__name__)
print("VERIFIED_SOURCE_GROUPS:", len(verified))
print("VERIFY_JSON:", json.dumps(verified, ensure_ascii=True))
print("GX_CONTEXT_VERIFICATION: PASS")
