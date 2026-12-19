# Reusable data cleaning utilities.

import pandas as pd


def missing_value_summary(dataframe):
    result = dataframe.isna().sum().to_frame("missing_count")
    result["missing_percent"] = (
        result["missing_count"] / len(dataframe) * 100
        if len(dataframe) else 0
    )
    return result.sort_values("missing_count", ascending=False)


def normalize_text(series):
    return series.astype("string").str.strip()