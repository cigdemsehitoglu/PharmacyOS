
# Load validated FDA data into PostgreSQL

from __future__ import annotations

import math

import pandas as pd
from sqlalchemy import text

from src.etl.common.database import engine
from src.etl.common.logging_config import setup_logger

logger = setup_logger("fda_loader")

BATCH_SIZE = 500


def clean_value(value):
    """Convert pandas/numpy missing values into database-safe values."""

    if value is None:
        return None

    try:
        if pd.isna(value):
            return None
    except (TypeError, ValueError):
        pass

    if hasattr(value, "item"):
        try:
            value = value.item()
        except (ValueError, AttributeError):
            pass

    if isinstance(value, float) and math.isnan(value):
        return None

    return value


def prepare_records(dataframe):
    """Convert a DataFrame into clean dictionaries."""

    if dataframe is None or dataframe.empty:
        return []

    return [
        {
            key: clean_value(value)
            for key, value in record.items()
        }
        for record in dataframe.to_dict(orient="records")
    ]


def batched(records, batch_size=BATCH_SIZE):
    """Yield records in batches."""

    for start in range(0, len(records), batch_size):
        yield records[start:start + batch_size]


def load_fda_data(transformed_data: dict) -> dict:
    """
    Load FDA products, ingredients and packages into PostgreSQL.

    Expected keys:
        products, ingredients, packages, rejected
    """

    products_records = prepare_records(transformed_data["products"])
    ingredients_records = prepare_records(transformed_data["ingredients"])
    packages_records = prepare_records(transformed_data["packages"])
    rejected_records = prepare_records(transformed_data["rejected"])

    counts = {
        "products_loaded": 0,
        "ingredients_loaded": 0,
        "packages_loaded": 0,
        "products_skipped": 0,
        "ingredients_skipped": 0,
        "packages_skipped": 0,
        "transform_rejected": len(rejected_records),
    }

    product_upsert = text("""
        INSERT INTO products (
            ndc,
            product_name,
            brand_name,
            generic_name,
            dosage_form,
            manufacturer,
            product_type,
            route,
            marketing_category,
            application_number,
            spl_id,
            marketing_start_date,
            marketing_end_date,
            listing_expiration_date,
            finished
        )
        VALUES (
            :ndc,
            :product_name,
            :brand_name,
            :generic_name,
            :dosage_form,
            :manufacturer,
            :product_type,
            :route,
            :marketing_category,
            :application_number,
            :spl_id,
            :marketing_start_date,
            :marketing_end_date,
            :listing_expiration_date,
            :finished
        )
        ON CONFLICT (ndc) DO UPDATE SET
            product_name = EXCLUDED.product_name,
            brand_name = EXCLUDED.brand_name,
            generic_name = EXCLUDED.generic_name,
            dosage_form = EXCLUDED.dosage_form,
            manufacturer = EXCLUDED.manufacturer,
            product_type = EXCLUDED.product_type,
            route = EXCLUDED.route,
            marketing_category = EXCLUDED.marketing_category,
            application_number = EXCLUDED.application_number,
            spl_id = EXCLUDED.spl_id,
            marketing_start_date = EXCLUDED.marketing_start_date,
            marketing_end_date = EXCLUDED.marketing_end_date,
            listing_expiration_date = EXCLUDED.listing_expiration_date,
            finished = EXCLUDED.finished
    """)

    get_product_ids = text("""
        SELECT ndc, product_id
        FROM products
        WHERE ndc = ANY(CAST(:ndcs AS varchar[]))
    """)

    ingredient_upsert = text("""
        INSERT INTO drug_ingredients (
            product_id,
            ingredient_name,
            strength
        )
        VALUES (
            :product_id,
            :ingredient_name,
            :strength
        )
        ON CONFLICT (product_id, ingredient_name, strength)
        DO NOTHING
    """)

    package_upsert = text("""
        INSERT INTO product_packages (
            product_id,
            package_ndc,
            description,
            marketing_start_date,
            sample
        )
        VALUES (
            :product_id,
            :package_ndc,
            :description,
            :marketing_start_date,
            :sample
        )
        ON CONFLICT (package_ndc) DO UPDATE SET
            product_id = EXCLUDED.product_id,
            description = EXCLUDED.description,
            marketing_start_date = EXCLUDED.marketing_start_date,
            sample = EXCLUDED.sample
    """)

    with engine.begin() as connection:

        # 1. Prepare and load products

        product_rows = []

        for record in products_records:
            ndc = record.get("product_ndc")

            if not ndc:
                counts["products_skipped"] += 1
                continue

            brand_name = record.get("brand_name")
            generic_name = record.get("generic_name")
            manufacturer = record.get("labeler_name")

            product_name = (
                brand_name
                or generic_name
                or manufacturer
                or ndc
            )

            product_rows.append({
                "ndc": ndc,
                "product_name": product_name,
                "brand_name": brand_name,
                "generic_name": generic_name,
                "dosage_form": record.get("dosage_form"),
                "manufacturer": manufacturer,
                "product_type": record.get("product_type"),
                "route": record.get("route"),
                "marketing_category": record.get("marketing_category"),
                "application_number": record.get("application_number"),
                "spl_id": record.get("spl_id"),
                "marketing_start_date": record.get("marketing_start_date"),
                "marketing_end_date": record.get("marketing_end_date"),
                "listing_expiration_date": record.get(
                    "listing_expiration_date"
                ),
                "finished": record.get("finished"),
            })

        for batch in batched(product_rows):
            connection.execute(product_upsert, batch)
            counts["products_loaded"] += len(batch)

        # 2. Retrieve product IDs

        all_ndcs = set()

        for records in (
            products_records,
            ingredients_records,
            packages_records,
        ):
            for record in records:
                ndc = record.get("product_ndc")
                if ndc:
                    all_ndcs.add(ndc)

        product_map = {}

        for ndc_batch in batched(list(all_ndcs)):
            result = connection.execute(
                get_product_ids,
                {"ndcs": ndc_batch},
            )

            for row in result:
                product_map[row.ndc] = row.product_id

        # 3. Prepare and load ingredients

        ingredient_rows = []
        seen_ingredients = set()

        for record in ingredients_records:
            ndc = record.get("product_ndc")
            ingredient_name = record.get("ingredient_name")
            product_id = product_map.get(ndc)

            if not product_id or not ingredient_name:
                counts["ingredients_skipped"] += 1
                continue

            strength = record.get("strength") or ""

            key = (product_id, ingredient_name, strength)

            if key in seen_ingredients:
                continue

            seen_ingredients.add(key)

            ingredient_rows.append({
                "product_id": product_id,
                "ingredient_name": ingredient_name,
                "strength": strength,
            })

        for batch in batched(ingredient_rows):
            connection.execute(ingredient_upsert, batch)
            counts["ingredients_loaded"] += len(batch)

        # 4. Prepare and load packages

        package_rows = []
        seen_packages = set()

        for record in packages_records:
            ndc = record.get("product_ndc")
            package_ndc = record.get("package_ndc")
            product_id = product_map.get(ndc)

            if not product_id or not package_ndc:
                counts["packages_skipped"] += 1
                continue

            if package_ndc in seen_packages:
                continue

            seen_packages.add(package_ndc)

            package_rows.append({
                "product_id": product_id,
                "package_ndc": package_ndc,
                "description": record.get("description"),
                "marketing_start_date": record.get(
                    "marketing_start_date"
                ),
                "sample": record.get("sample"),
            })

        for batch in batched(package_rows):
            connection.execute(package_upsert, batch)
            counts["packages_loaded"] += len(batch)

    logger.info(
        "FDA load completed: products=%s, ingredients=%s, packages=%s",
        counts["products_loaded"],
        counts["ingredients_loaded"],
        counts["packages_loaded"],
    )

    logger.info(
        "FDA skipped: products=%s, ingredients=%s, packages=%s",
        counts["products_skipped"],
        counts["ingredients_skipped"],
        counts["packages_skipped"],
    )

    logger.info(
        "FDA transform rejected records: %s",
        counts["transform_rejected"],
    )

    return counts



if __name__ == "__main__":
    from src.etl.fda.extract import extract_fda_records
    from src.etl.fda.transform import transform_fda_records

    logger.info("Starting FULL FDA archive ETL.")

    totals = {
        "input_batches": 0,
        "input_records": 0,
        "products_loaded": 0,
        "ingredients_loaded": 0,
        "packages_loaded": 0,
        "products_skipped": 0,
        "ingredients_skipped": 0,
        "packages_skipped": 0,
        "transform_rejected": 0,
    }

    for batch_number, raw_batch in enumerate(
        extract_fda_records(batch_size=1000),
        start=1,
    ):
        if not raw_batch:
            continue

        transformed = transform_fda_records(raw_batch)
        result = load_fda_data(transformed)

        totals["input_batches"] += 1
        totals["input_records"] += len(raw_batch)

        for key in totals:
            if key not in ("input_batches", "input_records"):
                totals[key] += result.get(key, 0)

        logger.info(
            "FDA progress | batch=%s | input=%s | products=%s | ingredients=%s | packages=%s",
            batch_number,
            totals["input_records"],
            totals["products_loaded"],
            totals["ingredients_loaded"],
            totals["packages_loaded"],
        )

    print("\nFULL FDA ETL RESULT")
    print("-------------------")

    for key, value in totals.items():
        print(f"{key}: {value}")

    logger.info("FULL FDA archive ETL completed.")
