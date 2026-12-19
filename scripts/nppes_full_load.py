
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.etl.nppes.extract import extract_nppes_files
from src.etl.nppes.transform import transform_nppes_data
from src.etl.nppes.load import load_nppes_data


def main():
    print("=" * 60)
    print("NPPES FULL ETL STARTED")
    print("=" * 60)

    archive_path = extract_nppes_files()

    print("\nEXTRACT: OK")
    print("Archive:", archive_path)

    batches = transform_nppes_data(archive_path)

    print("\nTRANSFORM + LOAD STARTED")

    result = load_nppes_data(batches)

    print("\nNPPES FULL ETL RESULT")
    print("-" * 60)

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\nNPPES FULL ETL COMPLETED")


if __name__ == "__main__":
    main()
