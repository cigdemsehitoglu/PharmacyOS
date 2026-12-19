
"""
NPPES ETL - Load Module

Loads pharmacy organizations and all matched pharmacy taxonomies
into PostgreSQL in bounded batches.
"""

from sqlalchemy import text

from src.etl.common.database import get_transaction
from src.etl.common.logging_config import setup_logger


logger = setup_logger("nppes_loader")

BATCH_SIZE = 1000


CREATE_TABLES = [
    """
    CREATE TABLE IF NOT EXISTS nppes_providers (
        provider_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        npi VARCHAR(10) NOT NULL UNIQUE,
        entity_type VARCHAR(10),
        organization_name TEXT,
        last_name TEXT,
        first_name TEXT,
        middle_name TEXT,
        credential TEXT,
        address_line_1 TEXT,
        address_line_2 TEXT,
        city TEXT,
        state VARCHAR(10),
        postal_code VARCHAR(20),
        country_code VARCHAR(10),
        telephone VARCHAR(30),
        taxonomy_code VARCHAR(30),
        is_primary_taxonomy BOOLEAN,
        deactivation_date DATE,
        reactivation_date DATE,
        last_update_date DATE,
        created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS nppes_provider_taxonomies (
        taxonomy_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        npi VARCHAR(10) NOT NULL
            REFERENCES nppes_providers(npi) ON DELETE CASCADE,
        taxonomy_code VARCHAR(30) NOT NULL,
        is_primary_taxonomy BOOLEAN NOT NULL DEFAULT FALSE,
        created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
        UNIQUE (npi, taxonomy_code)
    )
    """,
]


UPSERT_PROVIDER = text("""
INSERT INTO nppes_providers (
    npi, entity_type, organization_name,
    last_name, first_name, middle_name, credential,
    address_line_1, address_line_2, city, state,
    postal_code, country_code, telephone,
    taxonomy_code, is_primary_taxonomy,
    deactivation_date, reactivation_date, last_update_date
)
VALUES (
    :npi, :entity_type, :organization_name,
    :last_name, :first_name, :middle_name, :credential,
    :address_line_1, :address_line_2, :city, :state,
    :postal_code, :country_code, :telephone,
    :taxonomy_code, :is_primary_taxonomy,
    :deactivation_date, :reactivation_date, :last_update_date
)
ON CONFLICT (npi)
DO UPDATE SET
    entity_type = EXCLUDED.entity_type,
    organization_name = EXCLUDED.organization_name,
    last_name = EXCLUDED.last_name,
    first_name = EXCLUDED.first_name,
    middle_name = EXCLUDED.middle_name,
    credential = EXCLUDED.credential,
    address_line_1 = EXCLUDED.address_line_1,
    address_line_2 = EXCLUDED.address_line_2,
    city = EXCLUDED.city,
    state = EXCLUDED.state,
    postal_code = EXCLUDED.postal_code,
    country_code = EXCLUDED.country_code,
    telephone = EXCLUDED.telephone,
    taxonomy_code = EXCLUDED.taxonomy_code,
    is_primary_taxonomy = EXCLUDED.is_primary_taxonomy,
    deactivation_date = EXCLUDED.deactivation_date,
    reactivation_date = EXCLUDED.reactivation_date,
    last_update_date = EXCLUDED.last_update_date,
    updated_at = CURRENT_TIMESTAMP
""")


UPSERT_TAXONOMY = text("""
INSERT INTO nppes_provider_taxonomies (
    npi, taxonomy_code, is_primary_taxonomy
)
VALUES (
    :npi, :taxonomy_code, :is_primary_taxonomy
)
ON CONFLICT (npi, taxonomy_code)
DO UPDATE SET
    is_primary_taxonomy = EXCLUDED.is_primary_taxonomy
""")


def batched(items, batch_size):
    for start in range(0, len(items), batch_size):
        yield items[start:start + batch_size]


def create_nppes_tables(connection):
    for statement in CREATE_TABLES:
        connection.execute(text(statement))


def load_nppes_batch(batch):
    """Load one transformed NPPES chunk."""

    providers = batch.get("providers", [])
    taxonomies = batch.get("taxonomies", [])
    chunk_stats = batch.get("stats", {})

    loaded_providers = 0
    loaded_taxonomies = 0

    with get_transaction() as connection:

        create_nppes_tables(connection)

        for group in batched(providers, BATCH_SIZE):
            result = connection.execute(UPSERT_PROVIDER, group)
            loaded_providers += max(result.rowcount or 0, 0)

        for group in batched(taxonomies, BATCH_SIZE):
            result = connection.execute(UPSERT_TAXONOMY, group)
            loaded_taxonomies += max(result.rowcount or 0, 0)

    result = {
        "providers_received": len(providers),
        "providers_loaded": loaded_providers,
        "taxonomies_received": len(taxonomies),
        "taxonomies_loaded": loaded_taxonomies,
        "chunk": chunk_stats.get("chunk_number"),
    }

    logger.info("NPPES batch load completed: %s", result)

    return result


def load_nppes_data(transformed_batches):
    """
    Load an iterable of transformed NPPES batches.

    The entire dataset is never accumulated in memory.
    """

    totals = {
        "providers_received": 0,
        "providers_loaded": 0,
        "taxonomies_received": 0,
        "taxonomies_loaded": 0,
        "chunks_processed": 0,
    }

    for batch in transformed_batches:
        result = load_nppes_batch(batch)

        for key in (
            "providers_received",
            "providers_loaded",
            "taxonomies_received",
            "taxonomies_loaded",
        ):
            totals[key] += result[key]

        totals["chunks_processed"] += 1

    logger.info("NPPES full load completed: %s", totals)

    return totals


if __name__ == "__main__":
    print("NPPES LOAD MODULE: READY")
