# Load validated DailyMed data into PostgreSQL

# Load DailyMed SPL data into PostgreSQL

from datetime import datetime
from sqlalchemy import text

from src.etl.common.database import get_transaction
from src.etl.common.logging_config import setup_logger

logger = setup_logger("dailymed_loader")


CREATE_DAILYMED_TABLES = """
CREATE TABLE IF NOT EXISTS dailymed_labels (
    set_id VARCHAR(100) PRIMARY KEY,
    document_id VARCHAR(100),
    title TEXT,
    published_date DATE,
    manufacturer TEXT,
    category VARCHAR(50),
    source_filename TEXT,
    loaded_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS dailymed_label_products (
    label_product_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    set_id VARCHAR(100) NOT NULL
        REFERENCES dailymed_labels(set_id) ON DELETE CASCADE,
    product_id BIGINT NOT NULL
        REFERENCES products(product_id) ON DELETE CASCADE,
    ndc VARCHAR(20),
    UNIQUE (set_id, product_id)
);
"""


def normalize_ndc_candidates(ndc):
    """
    Return possible FDA product NDC formats.

    DailyMed may provide product-level or package-level NDC.
    For package NDC, use the first two segments.
    """

    if not ndc:
        return []

    parts = str(ndc).strip().split("-")

    if len(parts) >= 2:
        labeler = parts[0]
        product = parts[1]

        candidates = [
            f"{labeler}-{product}"
        ]

        # FDA may store a 3-digit product segment
        # as a 4-digit segment with a leading zero.
        if len(product) == 3:
            candidates.append(f"{labeler}-0{product}")

        # Support 4-digit labeler segments as well.
        if len(labeler) == 4:
            padded_labeler = f"0{labeler}"
            candidates.append(f"{padded_labeler}-{product}")

            if len(product) == 3:
                candidates.append(
                    f"{padded_labeler}-0{product}"
                )

        return list(dict.fromkeys(candidates))

    return [str(ndc).strip()]


def parse_published_date(value):
    """Convert DailyMed YYYYMMDD into a Python date."""

    if not value:
        return None

    try:
        return datetime.strptime(str(value), "%Y%m%d").date()
    except ValueError:
        return None


def load_dailymed_data(transformed_data):
    """
    Load DailyMed labels, product crosswalks and active ingredients.

    Expected input:
        labels
        ingredients
        ndc_crosswalk
        rejected
    """

    required_keys = {
        "labels",
        "ingredients",
        "ndc_crosswalk",
        "rejected",
    }

    missing = required_keys - set(transformed_data)

    if missing:
        raise ValueError(
            f"Missing transformed data keys: {sorted(missing)}"
        )

    labels = transformed_data["labels"]
    ingredients = transformed_data["ingredients"]
    ndc_crosswalk = transformed_data["ndc_crosswalk"]

    stats = {
        "labels_received": len(labels),
        "labels_loaded": 0,
        "products_matched": 0,
        "crosswalks_loaded": 0,
        "ingredients_loaded": 0,
        "unmatched_ndcs": 0,
        "unmatched_details": [],
        "rejected_received": len(transformed_data["rejected"]),
    }

    if not labels:
        logger.warning("No DailyMed labels to load.")
        return stats

    # Build NDC candidates and collect all possible FDA product NDCs.
    candidate_map = {}
    all_candidates = set()

    for row in ndc_crosswalk:
        set_id = row.get("set_id")
        ndc = row.get("ndc")

        if not set_id or not ndc:
            continue

        candidates = normalize_ndc_candidates(ndc)

        candidate_map[(set_id, ndc)] = candidates
        all_candidates.update(candidates)

    with get_transaction() as connection:

        # Create DailyMed-specific tables.
        for statement in CREATE_DAILYMED_TABLES.split(";"):
            if statement.strip():
                connection.execute(text(statement))

        # Retrieve matching FDA products.
        product_rows = []

        if all_candidates:
            result = connection.execute(
                text("""
                    SELECT product_id, ndc
                    FROM products
                    WHERE ndc = ANY(CAST(:ndcs AS varchar[]))
                """),
                {"ndcs": list(all_candidates)},
            )

            product_rows = result.mappings().all()

        products_by_ndc = {
            row["ndc"]: row["product_id"]
            for row in product_rows
        }

        # Insert or update DailyMed label metadata.
        label_sql = text("""
            INSERT INTO dailymed_labels (
                set_id,
                document_id,
                title,
                published_date,
                manufacturer,
                category,
                source_filename
            )
            VALUES (
                :set_id,
                :document_id,
                :title,
                :published_date,
                :manufacturer,
                :category,
                :source_filename
            )
            ON CONFLICT (set_id)
            DO UPDATE SET
                document_id = EXCLUDED.document_id,
                title = EXCLUDED.title,
                published_date = EXCLUDED.published_date,
                manufacturer = EXCLUDED.manufacturer,
                category = EXCLUDED.category,
                source_filename = EXCLUDED.source_filename,
                loaded_at = CURRENT_TIMESTAMP
        """)

        label_records = []

        for row in labels:
            if not row.get("set_id"):
                continue

            label_records.append({
                "set_id": row["set_id"],
                "document_id": row.get("document_id"),
                "title": row.get("title"),
                "published_date": parse_published_date(
                    row.get("published_date")
                ),
                "manufacturer": row.get("manufacturer"),
                "category": row.get("category"),
                "source_filename": row.get("source_filename"),
            })

        if label_records:
            connection.execute(label_sql, label_records)

        stats["labels_loaded"] = len(label_records)

        # Match DailyMed NDCs to FDA products.
        mapped_pairs = set()
        unmatched = set()

        for (set_id, ndc), candidates in candidate_map.items():

            matched_product_id = None
            matched_ndc = None

            for candidate in candidates:
                if candidate in products_by_ndc:
                    matched_product_id = products_by_ndc[candidate]
                    matched_ndc = candidate
                    break

            if matched_product_id is None:
                unmatched.add(ndc)
                continue

            mapped_pairs.add((
                set_id,
                matched_product_id,
                matched_ndc,
            ))

        # Save label-to-product relationships.
        crosswalk_sql = text("""
            INSERT INTO dailymed_label_products (
                set_id,
                product_id,
                ndc
            )
            VALUES (
                :set_id,
                :product_id,
                :ndc
            )
            ON CONFLICT (set_id, product_id)
            DO UPDATE SET ndc = EXCLUDED.ndc
        """)

        crosswalk_records = [
            {
                "set_id": set_id,
                "product_id": product_id,
                "ndc": ndc,
            }
            for set_id, product_id, ndc in mapped_pairs
        ]

        if crosswalk_records:
            connection.execute(
                crosswalk_sql,
                crosswalk_records,
            )

        stats["crosswalks_loaded"] = len(crosswalk_records)
        stats["products_matched"] = len({
            product_id
            for _, product_id, _ in mapped_pairs
        })

        # Update FDA product SPL references.
        product_spl_map = {}

        for set_id, product_id, _ in mapped_pairs:
            product_spl_map[product_id] = set_id

        update_spl_sql = text("""
            UPDATE products
            SET spl_id = :set_id
            WHERE product_id = :product_id
              AND (spl_id IS NULL OR spl_id = :set_id)
        """)

        for product_id, set_id in product_spl_map.items():
            connection.execute(
                update_spl_sql,
                {
                    "product_id": product_id,
                    "set_id": set_id,
                },
            )

        # Map active ingredients to matched FDA products.
        products_by_set = {}

        for set_id, product_id, _ in mapped_pairs:
            products_by_set.setdefault(set_id, set()).add(product_id)

        ingredient_records = set()

        for ingredient in ingredients:
            set_id = ingredient.get("set_id")
            name = ingredient.get("ingredient_name")
            strength = ingredient.get("strength") or ""

            if not set_id or not name:
                continue

            for product_id in products_by_set.get(set_id, set()):
                ingredient_records.add((
                    product_id,
                    name.strip(),
                    strength.strip(),
                ))

        ingredient_sql = text("""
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
            ON CONFLICT (
                product_id,
                ingredient_name,
                strength
            )
            DO NOTHING
        """)

        ingredient_payload = [
            {
                "product_id": product_id,
                "ingredient_name": name,
                "strength": strength,
            }
            for product_id, name, strength in ingredient_records
        ]

        if ingredient_payload:
            result = connection.execute(
                ingredient_sql,
                ingredient_payload,
            )
            stats["ingredients_loaded"] = max(result.rowcount, 0)

        stats["unmatched_ndcs"] = len(unmatched)
        stats["unmatched_details"] = sorted(unmatched)[:50]

    logger.info("DailyMed load completed: %s", stats)

    return stats


if __name__ == "__main__":
    print(
        "DailyMed loader module ready. "
        "Run it through the ETL pipeline."
    )
