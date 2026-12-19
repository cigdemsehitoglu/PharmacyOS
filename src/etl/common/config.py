
from pathlib import Path
import os

from dotenv import load_dotenv

# --------------------------------------------------
# Project directories
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATA_DIR = PROJECT_ROOT / "data"

RAW_DIR = DATA_DIR / "raw"
STAGING_DIR = DATA_DIR / "staging"
PROCESSED_DIR = DATA_DIR / "processed"
SAMPLE_DIR = DATA_DIR / "sample"
LOG_DIR = PROJECT_ROOT / "logs"

# Backward compatibility
RAW_DATA_DIR = RAW_DIR

# Source-specific directories
FDA_RAW_DIR = RAW_DIR / "fda"
DAILYMED_RAW_DIR = RAW_DIR / "dailymed"
NPPES_RAW_DIR = RAW_DIR / "nppes"

FDA_STAGING_DIR = STAGING_DIR / "fda"
DAILYMED_STAGING_DIR = STAGING_DIR / "dailymed"
NPPES_STAGING_DIR = STAGING_DIR / "nppes"

FDA_PROCESSED_DIR = PROCESSED_DIR / "fda"
DAILYMED_PROCESSED_DIR = PROCESSED_DIR / "dailymed"
NPPES_PROCESSED_DIR = PROCESSED_DIR / "nppes"


# --------------------------------------------------
# Environment variables
# --------------------------------------------------

load_dotenv(PROJECT_ROOT / ".env")


# --------------------------------------------------
# PostgreSQL configuration
# --------------------------------------------------

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "pharmacyos")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD")


# --------------------------------------------------
# ETL processing configuration
# --------------------------------------------------

BATCH_SIZE = int(os.getenv("ETL_BATCH_SIZE", "1000"))
CHUNK_SIZE = int(os.getenv("ETL_CHUNK_SIZE", "5000"))


# --------------------------------------------------
# Create required directories
# --------------------------------------------------

REQUIRED_DIRECTORIES = (
    RAW_DIR,
    STAGING_DIR,
    PROCESSED_DIR,
    SAMPLE_DIR,
    LOG_DIR,
    FDA_RAW_DIR,
    DAILYMED_RAW_DIR,
    NPPES_RAW_DIR,
    FDA_STAGING_DIR,
    DAILYMED_STAGING_DIR,
    NPPES_STAGING_DIR,
    FDA_PROCESSED_DIR,
    DAILYMED_PROCESSED_DIR,
    NPPES_PROCESSED_DIR,
)

for directory in REQUIRED_DIRECTORIES:
    directory.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# Source path helper
# --------------------------------------------------

def get_source_paths(source: str) -> dict:
    """Return raw, staging and processed paths for a data source."""

    allowed_sources = {
        "fda",
        "dailymed",
        "nppes",
    }

    source = source.lower().strip()

    if source not in allowed_sources:
        raise ValueError(f"Unsupported data source: {source}")

    return {
        "raw": RAW_DIR / source,
        "staging": STAGING_DIR / source,
        "processed": PROCESSED_DIR / source,
    }
