# PostgreSQL connection and database utilities

from contextlib import contextmanager

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.exc import SQLAlchemyError

from src.etl.common.config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD,
    BATCH_SIZE,
)
from src.etl.common.logging_config import setup_logger

logger = setup_logger("pharmacy_database")


def get_database_url():
    """Build a PostgreSQL connection URL safely."""

    if not DB_PASSWORD:
        raise ValueError(
            "DB_PASSWORD is missing. Check your project .env file."
        )

    return URL.create(
        drivername="postgresql+psycopg",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
    )


engine = create_engine(
    get_database_url(),
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10,
    future=True,
)


def test_connection() -> bool:
    """Check whether PostgreSQL is reachable."""

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        logger.info("PostgreSQL connection successful.")
        return True

    except (SQLAlchemyError, ValueError):
        logger.exception("PostgreSQL connection failed.")
        return False


@contextmanager
def get_connection():
    """Provide a database connection with automatic cleanup."""

    with engine.connect() as connection:
        yield connection


@contextmanager
def get_transaction():
    """Provide a transaction that commits or rolls back automatically."""

    with engine.begin() as connection:
        yield connection


def insert_dataframe(
    dataframe,
    table_name: str,
    if_exists: str = "append",
    chunksize: int = BATCH_SIZE,
):
    """
    Insert a Pandas DataFrame into PostgreSQL in batches.

    Table names must be trusted, predefined project table names.
    """

    if dataframe.empty:
        logger.warning("No records to insert into %s.", table_name)
        return 0

    dataframe.to_sql(
        name=table_name,
        con=engine,
        if_exists=if_exists,
        index=False,
        chunksize=chunksize,
        method="multi",
    )

    inserted_count = len(dataframe)
    logger.info(
        "%s records inserted into %s.",
        inserted_count,
        table_name,
    )

    return inserted_count


def close_database():
    """Dispose of the connection pool."""

    engine.dispose()
    logger.info("Database connection pool closed.")


if __name__ == "__main__":
    if test_connection():
        print("Database connection: OK")
    else:
        print("Database connection: FAILED")
