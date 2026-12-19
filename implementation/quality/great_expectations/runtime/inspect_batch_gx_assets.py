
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
        print("DETAIL:", str(exc)[:500])
        continue

    print("DATASOURCE_TYPE:", type(data_source).__name__)

    assets = getattr(data_source, "assets", [])

    if isinstance(assets, dict):
        asset_list = list(assets.values())
    else:
        asset_list = list(assets)

    print("ASSET_COUNT:", len(asset_list))

    for asset in asset_list:
        print(
            "ASSET:",
            getattr(asset, "name", "<unnamed>"),
            "|",
            type(asset).__name__,
        )

        definitions = getattr(
            asset,
            "batch_definitions",
            [],
        )

        if isinstance(definitions, dict):
            definitions = list(definitions.values())
        else:
            definitions = list(definitions)

        for definition in definitions:
            print(
                "  BATCH_DEFINITION:",
                getattr(definition, "name", "<unnamed>"),
            )

print("\nGX_DATASOURCE_INSPECTION: COMPLETE")
print("DATABASE_QUERY_EXECUTED: False")
