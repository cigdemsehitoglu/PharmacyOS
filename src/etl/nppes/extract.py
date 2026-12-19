
"""
NPPES ETL - Extract Module

Downloads or reuses the official CMS NPPES V2 archive.
"""

from pathlib import Path
import zipfile

import requests

from src.etl.common.config import NPPES_RAW_DIR
from src.etl.common.logging_config import setup_logger


logger = setup_logger("nppes_extractor")

NPPES_DOWNLOAD_URL = (
    "https://download.cms.gov/nppes/"
    "NPPES_Data_Dissemination_November_2026_V2.zip"
)

REQUEST_TIMEOUT = 120
CHUNK_SIZE = 1024 * 1024


def validate_nppes_archive(archive_path: Path) -> Path:
    """Validate ZIP structure and locate the main NPPES CSV."""

    archive_path = Path(archive_path)

    if not archive_path.exists() or archive_path.stat().st_size == 0:
        raise FileNotFoundError(
            f"NPPES archive missing or empty: {archive_path}"
        )

    if not zipfile.is_zipfile(archive_path):
        raise ValueError("NPPES archive is not a valid ZIP file.")

    with zipfile.ZipFile(archive_path, "r") as archive:
        csv_files = [
            name for name in archive.namelist()
            if name.lower().endswith(".csv")
            and "npidata" in name.lower()
            and "fileheader" not in name.lower()
        ]

        if not csv_files:
            raise ValueError("Main NPPES provider CSV not found in ZIP.")

    logger.info("NPPES archive validated: %s", archive_path)
    return archive_path


def download_nppes_file(
    url: str = NPPES_DOWNLOAD_URL,
    output_dir: Path = NPPES_RAW_DIR,
) -> Path:

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    filename = url.split("/")[-1].split("?")[0]
    output_path = output_dir / filename

    if output_path.exists():
        logger.info("Existing NPPES archive found: %s", output_path)
        return validate_nppes_archive(output_path)

    logger.info("Starting NPPES download: %s", url)

    temporary_path = output_path.with_suffix(
        output_path.suffix + ".part"
    )

    try:
        total_bytes = 0

        with requests.get(
            url,
            stream=True,
            timeout=REQUEST_TIMEOUT,
        ) as response:

            response.raise_for_status()

            with open(temporary_path, "wb") as file:
                for chunk in response.iter_content(
                    chunk_size=CHUNK_SIZE
                ):
                    if chunk:
                        file.write(chunk)
                        total_bytes += len(chunk)

        if total_bytes == 0:
            raise ValueError("Downloaded NPPES archive is empty.")

        validate_nppes_archive(temporary_path)
        temporary_path.replace(output_path)

        logger.info(
            "NPPES download completed: %.2f MB",
            total_bytes / (1024 * 1024),
        )

        return output_path

    except Exception:
        if temporary_path.exists():
            temporary_path.unlink()

        logger.exception("NPPES download failed.")
        raise


def extract_nppes_files() -> Path:
    """
    Return the validated raw NPPES ZIP archive.

    The large archive is processed directly without full extraction.
    """

    logger.info("NPPES extraction stage started.")

    archive_path = download_nppes_file()

    logger.info("NPPES extraction stage completed: %s", archive_path)

    return archive_path


if __name__ == "__main__":
    result = extract_nppes_files()
    print("NPPES ARCHIVE:", result)
