
import inspect
import great_expectations as gx

CONTEXT_DIR = (
    r"E:\Projects\pharmacy-management-system"
    r"\implementation\quality\gx"
)

DATASOURCE_NAME = "pharmacyos_postgres"

context = gx.get_context(
    context_root_dir=CONTEXT_DIR
)

datasource = context.data_sources.get(
    DATASOURCE_NAME
)

print("GX_VERSION:", gx.__version__)
print("DATASOURCE_NAME:", datasource.name)
print("DATASOURCE_TYPE:", type(datasource).__name__)

for method_name in [
    "add_query_asset",
    "get_execution_engine",
]:
    method = getattr(datasource, method_name, None)

    if method is not None:
        try:
            print(
                method_name,
                inspect.signature(method),
            )
        except Exception:
            print(method_name, "AVAILABLE")


print("\nEXECUTION ENGINE INSPECTION")

try:
    execution_engine = datasource.get_execution_engine()

    print(
        "EXECUTION_ENGINE_TYPE:",
        type(execution_engine).__name__,
    )

    engine = getattr(
        execution_engine,
        "engine",
        None,
    )

    print("SQLALCHEMY_ENGINE_AVAILABLE:", engine is not None)

    if engine is not None:
        from sqlalchemy import text

        with engine.connect() as connection:
            transaction_read_only = connection.execute(
                text("SHOW transaction_read_only")
            ).scalar()

            default_transaction_read_only = connection.execute(
                text("SHOW default_transaction_read_only")
            ).scalar()

            database_name = connection.execute(
                text("SELECT current_database()")
            ).scalar()

            print("DATABASE_NAME:", database_name)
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
                    "The active transaction is not read-only."
                )

            if str(default_transaction_read_only).lower() != "on":
                raise RuntimeError(
                    "The PostgreSQL default is not read-only."
                )

            print("READ_ONLY_CONNECTION: PASS")

    else:
        print(
            "ENGINE_ACCESS_REQUIRES_ALTERNATE_INSPECTION"
        )

except Exception as exc:
    print(
        "EXECUTION_ENGINE_INSPECTION_ERROR:",
        type(exc).__name__,
        str(exc)[:500],
    )
    raise


print("\nEXISTING POSTGRES ASSETS")

assets = getattr(datasource, "assets", [])

if callable(assets):
    assets = assets()

if isinstance(assets, dict):
    asset_items = list(assets.values())
else:
    asset_items = list(assets)

for asset in asset_items:
    print(
        "ASSET:",
        getattr(asset, "name", "<unnamed>"),
        "| TYPE:",
        type(asset).__name__,
    )

print("\nPOSTGRES_DATASOURCE_INSPECTION_COMPLETE")
