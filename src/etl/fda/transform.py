# Transform and clean FDA data

# Transform FDA NDC source records

from datetime import datetime

import pandas as pd

from src.etl.common.logging_config import setup_logger

logger = setup_logger("fda_transform")


def clean_text(value):
    """Normalize text values without changing their meaning."""

    if value is None:
        return None

    if not isinstance(value, str):
        return value

    value = value.strip()

    return value if value else None


def parse_date(value):
    """Convert FDA date strings into Python date objects."""

    if not value:
        return None

    try:
        return datetime.strptime(
            str(value),
            "%Y%m%d",
        ).date()
    except ValueError:
        try:
            parsed = pd.to_datetime(value, errors="coerce")
            return None if pd.isna(parsed) else parsed.date()
        except (ValueError, TypeError):
            return None


def parse_boolean(value):
    """Normalize boolean values."""

    if isinstance(value, bool):
        return value

    if isinstance(value, str):
        return value.strip().lower() in {"true", "1", "yes"}

    return bool(value) if value is not None else None


def transform_fda_records(records):
    """
    Transform raw FDA records into separate product,
    ingredient and package datasets.

    Records without product_ndc are collected as rejected.
    """

    products = []
    ingredients = []
    packages = []
    rejected = []

    for record in records:

        product_ndc = clean_text(record.get("product_ndc"))

        if not product_ndc:
            rejected.append({
                "reason": "Missing product_ndc",
                "raw_record": record,
            })
            continue

        # 1. Product-level data
        products.append({
            "product_ndc": product_ndc,
            "product_type": clean_text(record.get("product_type")),
            "brand_name": clean_text(record.get("brand_name")),
            "generic_name": clean_text(record.get("generic_name")),
            "labeler_name": clean_text(record.get("labeler_name")),
            "dosage_form": clean_text(record.get("dosage_form")),
            "route": "; ".join(record.get("route", []))
                if isinstance(record.get("route"), list)
                else clean_text(record.get("route")),
            "marketing_category": clean_text(
                record.get("marketing_category")
            ),
            "application_number": clean_text(
                record.get("application_number")
            ),
            "spl_id": clean_text(record.get("spl_id")),
            "marketing_start_date": parse_date(
                record.get("marketing_start_date")
            ),
            "marketing_end_date": parse_date(
                record.get("marketing_end_date")
            ),
            "listing_expiration_date": parse_date(
                record.get("listing_expiration_date")
            ),
            "finished": parse_boolean(record.get("finished")),
        })

        # 2. Active ingredients
        active_ingredients = record.get("active_ingredients") or []

        for ingredient in active_ingredients:
            if not isinstance(ingredient, dict):
                continue

            ingredients.append({
                "product_ndc": product_ndc,
                "ingredient_name": clean_text(
                    ingredient.get("name")
                ),
                "strength": clean_text(
                    ingredient.get("strength")
                ),
            })

        # 3. Package-level data
        packaging_records = record.get("packaging") or []

        for package in packaging_records:
            if not isinstance(package, dict):
                continue

            packages.append({
                "product_ndc": product_ndc,
                "package_ndc": clean_text(
                    package.get("package_ndc")
                ),
                "description": clean_text(
                    package.get("description")
                ),
                "marketing_start_date": parse_date(
                    package.get("marketing_start_date")
                ),
                "sample": parse_boolean(
                    package.get("sample")
                ),
            })

    product_df = pd.DataFrame(products)
    ingredient_df = pd.DataFrame(ingredients)
    package_df = pd.DataFrame(packages)
    rejected_df = pd.DataFrame(rejected)

    # Remove exact duplicate rows within each dataset.
    product_df = product_df.drop_duplicates(
        subset=["product_ndc"]
    )

    ingredient_df = ingredient_df.drop_duplicates()

    package_df = package_df.drop_duplicates(
        subset=["package_ndc"]
    )

    report = {
        "input_records": len(records),
        "products": len(product_df),
        "ingredients": len(ingredient_df),
        "packages": len(package_df),
        "rejected": len(rejected_df),
    }

    logger.info("FDA transformation completed.")

    for key, value in report.items():
        logger.info("%s: %s", key, value)

    return {
        "products": product_df,
        "ingredients": ingredient_df,
        "packages": package_df,
        "rejected": rejected_df,
        "report": report,
    }


def main():
    """Run a transformation test on the first FDA batch."""

    from src.etl.fda.extract import extract_fda_records

    logger.info("Starting FDA transformation test.")

    batches = extract_fda_records(batch_size=1000)

    first_batch = next(batches, [])

    if not first_batch:
        logger.warning("No FDA records available for transformation.")
        return

    result = transform_fda_records(first_batch)

    print("\nFDA TRANSFORMATION REPORT")

    for key, value in result["report"].items():
        print(f"{key}: {value}")

    print("\nPRODUCT SAMPLE")
    print(result["products"].head(3).to_string(index=False))

    print("\nINGREDIENT SAMPLE")
    print(result["ingredients"].head(3).to_string(index=False))

    print("\nPACKAGE SAMPLE")
    print(result["packages"].head(3).to_string(index=False))


if __name__ == "__main__":
    main()
