
"""
PharmacyOS ETL Pipeline

Central orchestration for:
1. FDA NDC data
2. DailyMed SPL data
3. CMS NPPES pharmacy organization data

Usage:
    python -m src.etl.run_pipeline
    python -m src.etl.run_pipeline --fda-only
    python -m src.etl.run_pipeline --dailymed-only
    python -m src.etl.run_pipeline --nppes-only
"""

import argparse
import logging
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from src.etl.common.logging_config import setup_logger

from src.etl.fda.extract import extract_fda_records
from src.etl.fda.transform import transform_fda_records
from src.etl.fda.load import load_fda_data

from src.etl.dailymed.extract import extract_dailymed_files
from src.etl.dailymed.transform import transform_dailymed_files
from src.etl.dailymed.load import load_dailymed_data

from src.etl.nppes.extract import extract_nppes_files
from src.etl.nppes.transform import transform_nppes_data
from src.etl.nppes.load import load_nppes_data


logger = setup_logger("pharmacyos_pipeline")

FDA_BATCH_SIZE = 1000
NPPES_CHUNK_SIZE = 50000


def run_fda_pipeline():
    """Extract, transform and load FDA data incrementally."""

    print("\n" + "=" * 65)
    print("FDA ETL STARTED")
    print("=" * 65)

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
        extract_fda_records(batch_size=FDA_BATCH_SIZE),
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

        if batch_number % 10 == 0:
            print(
                f"FDA progress | batch={batch_number} "
                f"| records={totals['input_records']:,} "
                f"| products={totals['products_loaded']:,}"
            )

    print("\nFDA ETL RESULT")
    for key, value in totals.items():
        print(f"{key}: {value:,}")

    logger.info("FDA pipeline completed: %s", totals)

    return totals


def run_dailymed_pipeline():
    """Extract, transform and load DailyMed SPL data."""

    print("\n" + "=" * 65)
    print("DAILYMED ETL STARTED")
    print("=" * 65)

    extracted_files = extract_dailymed_files()

    transformed = transform_dailymed_files(extracted_files)

    result = load_dailymed_data(transformed)

    print("\nDAILYMED ETL RESULT")

    for key, value in result.items():
        if key == "unmatched_details":
            continue
        print(f"{key}: {value}")

    logger.info("DailyMed pipeline completed: %s", result)

    return result


def run_nppes_pipeline():
    """Extract, transform and load NPPES data incrementally."""

    print("\n" + "=" * 65)
    print("NPPES ETL STARTED")
    print("=" * 65)

    archive_path = extract_nppes_files()

    print(f"NPPES archive: {archive_path}")

    transformed_batches = transform_nppes_data(
        archive_path,
        chunksize=NPPES_CHUNK_SIZE,
    )

    result = load_nppes_data(transformed_batches)

    print("\nNPPES ETL RESULT")

    for key, value in result.items():
        print(f"{key}: {value:,}")

    logger.info("NPPES pipeline completed: %s", result)

    return result


def main():
    parser = argparse.ArgumentParser(
        description="PharmacyOS ETL Pipeline"
    )

    group = parser.add_mutually_exclusive_group()

    group.add_argument(
        "--fda-only",
        action="store_true",
        help="Run only FDA ETL",
    )

    group.add_argument(
        "--dailymed-only",
        action="store_true",
        help="Run only DailyMed ETL",
    )

    group.add_argument(
        "--nppes-only",
        action="store_true",
        help="Run only NPPES ETL",
    )

    args = parser.parse_args()

    selected = []

    if args.fda_only:
        selected = [("FDA", run_fda_pipeline)]
    elif args.dailymed_only:
        selected = [("DailyMed", run_dailymed_pipeline)]
    elif args.nppes_only:
        selected = [("NPPES", run_nppes_pipeline)]
    else:
        selected = [
            ("FDA", run_fda_pipeline),
            ("DailyMed", run_dailymed_pipeline),
            ("NPPES", run_nppes_pipeline),
        ]

    print("\n" + "#" * 65)
    print("PHARMACYOS ETL PIPELINE")
    print("#" * 65)

    started_at = time.time()
    results = {}

    try:
        for name, pipeline_function in selected:
            stage_started = time.time()

            print(f"\nStarting {name} stage...")

            results[name] = pipeline_function()

            elapsed = time.time() - stage_started

            print(
                f"\n{name} completed successfully "
                f"in {elapsed:.1f} seconds."
            )

    except Exception:
        logger.exception("PharmacyOS ETL pipeline failed.")
        print("\nPIPELINE FAILED. Check the error above and the log.")
        raise

    total_elapsed = time.time() - started_at

    print("\n" + "#" * 65)
    print("PHARMACYOS ETL PIPELINE COMPLETED")
    print("#" * 65)

    for name in results:
        print(f"{name}: SUCCESS")

    print(f"Total runtime: {total_elapsed:.1f} seconds")


if __name__ == "__main__":
    main()
