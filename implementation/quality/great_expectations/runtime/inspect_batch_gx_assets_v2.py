
import sys
import great_expectations as gx

from pathlib import Path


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


def collection_items(collection):
    if isinstance(collection, dict):
        return list(collection.values())

    try:
        return list(collection)
    except TypeError:
        return []


print("GX_VERSION:", gx.__version__)
print("CONTEXT_TYPE:", type(context).__name__)

for datasource_name in [
    "pharmacyos_postgres",
    "pharmacyos_gx_source_results_pandas",
]:
    print("\nDATASOURCE:", datasource_name)

    try:
        data_source = context.data_sources.get(
            datasource_name
        )
    except Exception as exc:
        print("DATASOURCE_STATUS: NOT_FOUND")
        print("ERROR_TYPE:", type(exc).__name__)
        continue

    print("DATASOURCE_TYPE:", type(data_source).__name__)

    assets = collection_items(
        getattr(data_source, "assets", [])
    )

    print("ASSET_COUNT:", len(assets))

    for asset in assets:
        asset_name = getattr(
            asset,
            "name",
            "<unnamed>",
        )

        print(
            "ASSET:",
            asset_name,
            "|",
            type(asset).__name__,
        )

        definitions = collection_items(
            getattr(asset, "batch_definitions", [])
        )

        for definition in definitions:
            print(
                "  BATCH_DEFINITION:",
                getattr(definition, "name", "<unnamed>"),
            )

print("\nGX_ASSET_INSPECTION_COMPLETE")
print("DATABASE_QUERY_EXECUTED: False")
