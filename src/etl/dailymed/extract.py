# Extract DailyMed SPL data

from pathlib import Path
from zipfile import ZipFile, BadZipFile
from typing import Iterator
import logging

from src.etl.common.config import RAW_DATA_DIR

logger = logging.getLogger("dailymed_extractor")

ARCHIVE_PATH = (
    Path(RAW_DATA_DIR)
    / "dailymed"
    / "dm_spl_daily_update_12112026.zip"
)

TARGET_CATEGORIES = {"prescription", "otc"}


def extract_dailymed_files(
    archive_path: Path = ARCHIVE_PATH,
) -> Iterator[dict]:
    """
    Read DailyMed daily update archive without extracting
    all files to disk.

    Yields metadata and bytes for prescription and OTC SPL ZIPs.
    """

    archive_path = Path(archive_path)

    if not archive_path.exists():
        raise FileNotFoundError(
            f"DailyMed archive not found: {archive_path}"
        )

    try:
        with ZipFile(archive_path, "r") as archive:
            members = archive.namelist()

            selected_files = [
                name
                for name in members
                if len(name.split("/")) == 2
                and name.split("/")[0] in TARGET_CATEGORIES
                and name.lower().endswith(".zip")
            ]

            logger.info(
                "DailyMed archive opened. Selected ZIP files: %s",
                len(selected_files),
            )

            for index, member in enumerate(selected_files, start=1):
                category = member.split("/")[0]

                with archive.open(member) as file:
                    content = file.read()

                yield {
                    "category": category,
                    "filename": Path(member).name,
                    "archive_member": member,
                    "content": content,
                    "size_bytes": len(content),
                }

                logger.info(
                    "Extracted %s/%s: %s (%s bytes)",
                    index,
                    len(selected_files),
                    member,
                    len(content),
                )

    except BadZipFile as exc:
        logger.exception("Invalid DailyMed ZIP archive.")
        raise exc


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    total_files = 0
    total_bytes = 0

    for item in extract_dailymed_files():
        total_files += 1
        total_bytes += item["size_bytes"]

    print("\nDAILYMED EXTRACT RESULT")
    print("----------------------")
    print(f"Selected ZIP files: {total_files}")
    print(f"Total bytes read: {total_bytes:,}")
    print("Categories: prescription, otc")
