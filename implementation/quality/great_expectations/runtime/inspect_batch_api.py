
import sys
import inspect
from pathlib import Path
import great_expectations as gx

project_root = Path(sys.argv[1])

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

for source_name in [
    "pharmacyos_postgres",
    "pharmacyos_gx_source_results_pandas",
]:
    print("\nDATASOURCE:", source_name)

    try:
        source = context.data_sources.get(source_name)
    except Exception as exc:
        print("STATUS: NOT_FOUND")
        print("DETAIL:", str(exc)[:300])
        continue

    print("TYPE:", type(source).__name__)

    for method_name in [
        "add_query_asset",
        "add_table_asset",
        "get_asset",
    ]:
        method = getattr(source, method_name, None)

        if method is None:
            print(method_name, ": NOT_AVAILABLE")
        else:
            try:
                print(
                    method_name,
                    ":",
                    inspect.signature(method),
                )
            except Exception:
                print(method_name, ": AVAILABLE")

    assets = getattr(source, "assets", [])
    assets = list(assets.values()) if isinstance(
        assets, dict
    ) else list(assets)

    print("ASSET_COUNT:", len(assets))

    for asset in assets:
        print(
            "ASSET:",
            getattr(asset, "name", None),
            "| TYPE:",
            type(asset).__name__,
        )

        for method_name in [
            "add_batch_definition_whole_table",
            "add_batch_definition",
        ]:
            method = getattr(asset, method_name, None)

            if method is not None:
                try:
                    print(
                        " ",
                        method_name,
                        inspect.signature(method),
                    )
                except Exception:
                    print(" ", method_name, "AVAILABLE")

print("\nINSPECTION_COMPLETE")
print("DATABASE_QUERY_EXECUTED: False")
print("GX_CONFIGURATION_MODIFIED: False")
