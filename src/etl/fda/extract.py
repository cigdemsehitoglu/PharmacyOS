# Extract FDA NDC source data

from pathlib import Path
from zipfile import ZipFile, BadZipFile

import ijson

from src.etl.common.config import get_source_paths
from src.etl.common.logging_config import setup_logger

logger = setup_logger("fda_extract")

SOURCE_PATHS = get_source_paths("fda")

RAW_DIR = SOURCE_PATHS["raw"]
DEFAULT_ARCHIVE = RAW_DIR / "drug-ndc-0001-of-0001.json.zip"


def validate_archive(archive_path: Path) -> str:
    """Check the ZIP archive and locate its JSON file."""

    if not archive_path.exists():
        raise FileNotFoundError(
            f"FDA archive not found: {archive_path}"
        )

    try:
        with ZipFile(archive_path, "r") as archive:
            corrupted_file = archive.testzip()

            if corrupted_file:
                raise BadZipFile(
                    f"Corrupted ZIP member: {corrupted_file}"
                )

            json_files = [
                name
                for name in archive.namelist()
                if name.lower().endswith(".json")
            ]

            if len(json_files) != 1:
                raise ValueError(
                    f"Expected one JSON file, found: {json_files}"
                )

            logger.info(
                "FDA archive validated: %s",
                archive_path.name,
            )

            return json_files[0]

    except BadZipFile:
        logger.exception("FDA ZIP archive is invalid.")
        raise


def extract_fda_records(
    archive_path: Path = DEFAULT_ARCHIVE,
    batch_size: int = 1000,
):
    """
    Read FDA NDC records incrementally from the ZIP archive.

    Yields lists of records instead of loading the full JSON
    results array into memory.
    """

    if batch_size <= 0:
        raise ValueError("batch_size must be greater than zero.")

    json_member = validate_archive(archive_path)

    records_batch = []
    total_records = 0

    with ZipFile(archive_path, "r") as archive:
        with archive.open(json_member, "r") as json_file:

            for record in ijson.items(
                json_file,
                "results.item",
            ):
                records_batch.append(record)
                total_records += 1

                if len(records_batch) >= batch_size:
                    yield records_batch
                    records_batch = []

            if records_batch:
                yield records_batch

    logger.info(
        "FDA extraction completed. Total records: %s",
        total_records,
    )


def main():
    """Run a small extraction test without saving source data."""

    logger.info("Starting FDA extraction test.")

    total_records = 0

    for batch in extract_fda_records(batch_size=1000):
        total_records += len(batch)

        if total_records <= 5:
            for record in batch[:5]:
                logger.info(
                    "Sample FDA product: %s",
                    record.get("product_ndc"),
                )

    logger.info(
        "FDA extraction test completed. Records read: %s",
        total_records,
    )


if __name__ == "__main__":
    main()
