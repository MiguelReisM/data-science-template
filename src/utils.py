"""
utils.py — Reusable helper functions for the project.

Import in notebooks with:
    import sys
    sys.path.append("../src")
    from utils import load_csv
"""

from pathlib import Path

import pandas as pd


def load_csv(filename: str, folder: str = "raw") -> pd.DataFrame:
    """
    Load a CSV file from the data folder.

    Parameters
    ----------
    filename : str
        Name of the CSV file (e.g. "transactions.csv").
    folder : str
        Subfolder inside data/ ("raw" or "processed"). Default "raw".

    Returns
    -------
    pd.DataFrame
    """
    base = Path(__file__).resolve().parent.parent / "data" / folder
    path = base / filename
    return pd.read_csv(path)


def save_processed(df: pd.DataFrame, filename: str) -> Path:
    """Save a DataFrame to data/processed/ and return the path."""
    base = Path(__file__).resolve().parent.parent / "data" / "processed"
    base.mkdir(parents=True, exist_ok=True)
    path = base / filename
    df.to_csv(path, index=False)
    return path


def summarize(df: pd.DataFrame) -> pd.DataFrame:
    """Quick overview of a DataFrame: dtypes, non-null counts, and nulls."""
    return pd.DataFrame(
        {
            "dtype": df.dtypes,
            "non_null": df.notna().sum(),
            "nulls": df.isna().sum(),
            "null_pct": (df.isna().mean() * 100).round(2),
        }
    )
