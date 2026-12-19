# Reusable data validation utilities

import pandas as pd


def check_required_columns(
    dataframe: pd.DataFrame,
    required_columns: list[str],
) -> None:
    """Raise an error if required columns are missing."""

    missing = [
        column
        for column in required_columns
        if column not in dataframe.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )


def find_null_records(
    dataframe: pd.DataFrame,
    required_columns: list[str],
) -> pd.DataFrame:
    """Return rows containing null values in required columns."""

    check_required_columns(dataframe, required_columns)

    return dataframe[
        dataframe[required_columns].isna().any(axis=1)
    ].copy()


def find_duplicate_records(
    dataframe: pd.DataFrame,
    columns: list[str],
) -> pd.DataFrame:
    """Return duplicate records based on selected columns."""

    check_required_columns(dataframe, columns)

    return dataframe[
        dataframe.duplicated(subset=columns, keep=False)
    ].copy()


def validate_column_types(
    dataframe: pd.DataFrame,
    expected_types: dict[str, type],
) -> dict[str, str]:
    """
    Check whether columns contain values of expected Python types.

    Returns a dictionary containing validation errors.
    """

    check_required_columns(
        dataframe,
        list(expected_types.keys()),
    )

    errors = {}

    for column, expected_type in expected_types.items():
        invalid_mask = dataframe[column].dropna().map(
            lambda value: not isinstance(value, expected_type)
        )

        if invalid_mask.any():
            errors[column] = (
                f"Expected {expected_type.__name__}"
            )

    return errors


def validate_dataframe(
    dataframe: pd.DataFrame,
    required_columns: list[str],
    unique_columns: list[str] | None = None,
) -> dict:
    """
    Generate a general data quality report.

    Source-specific validation rules should remain
    inside their respective ETL modules.
    """

    check_required_columns(dataframe, required_columns)

    null_records = find_null_records(
        dataframe,
        required_columns,
    )

    duplicate_records = pd.DataFrame()

    if unique_columns:
        duplicate_records = find_duplicate_records(
            dataframe,
            unique_columns,
        )

    return {
        "total_records": len(dataframe),
        "valid_records": (
            len(dataframe)
            - len(null_records)
        ),
        "records_with_nulls": len(null_records),
        "duplicate_records": len(duplicate_records),
        "is_empty": dataframe.empty,
    }


if __name__ == "__main__":
    sample_data = pd.DataFrame({
        "ndc": ["12345-6789-01", "12345-6789-02", None],
        "product_name": ["Product A", "Product B", "Product C"],
    })

    report = validate_dataframe(
        dataframe=sample_data,
        required_columns=["ndc", "product_name"],
        unique_columns=["ndc"],
    )

    print("Validation test report:")
    for key, value in report.items():
        print(f"{key}: {value}")
