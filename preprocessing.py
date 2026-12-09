import numpy as np
import pandas as pd

from pathlib import Path


def load_data(file_path):
    """
    Load data from a CSV or JSON file.

    Parameters:
        file_path (str): Location of the input file.

    Returns:
        pandas.DataFrame: Imported dataset.
    """

    path = Path(file_path)

    if not path.exists():

        raise FileNotFoundError(
            f"File not found: {path}"
        )

    if path.suffix.lower() == ".csv":

        data = pd.read_csv(path)

    elif path.suffix.lower() == ".json":

        data = pd.read_json(path)

    else:

        raise ValueError(
            "Only CSV and JSON formats are supported."
        )

    if data.empty:

        raise ValueError("Dataset is empty.")

    return data


def clean_data(data, numeric_columns):
    """
    Handle missing values, duplicates and invalid data types.

    Parameters:
        data (pandas.DataFrame): Original dataset.
        numeric_columns (list): Numerical attributes.

    Returns:
        pandas.DataFrame: Cleaned dataset.
    """

    if not isinstance(data, pd.DataFrame):

        raise TypeError(
            "Input must be a pandas DataFrame."
        )

    if data.empty:

        raise ValueError("Dataset cannot be empty.")

    data = data.copy()

    for column in numeric_columns:

        if column not in data.columns:

            raise ValueError(
                f"Missing required column: {column}"
            )

    # Remove duplicate records
    data = data.drop_duplicates().copy()

    # Handle numerical columns
    for column in numeric_columns:

        data[column] = pd.to_numeric(
            data[column],
            errors="coerce"
        )

        # Treat infinite and negative values as invalid
        data[column] = data[column].replace(
            [np.inf, -np.inf],
            np.nan
        )

        data.loc[
            data[column] < 0,
            column
        ] = np.nan

        median_value = data[column].median()

        if pd.isna(median_value):

            raise ValueError(
                f"No valid numerical values in {column}"
            )

        # Replace missing values with median
        data[column] = data[column].fillna(
            median_value
        )

    # Handle categorical columns
    categorical_columns = data.select_dtypes(
        include=["object", "string", "category"]
    ).columns

    for column in categorical_columns:

        data[column] = (
            data[column]
            .astype("string")
            .str.strip()
        )

        data[column] = data[column].replace(
            "",
            pd.NA
        )

        data[column] = data[column].fillna(
            "Unknown"
        )

    # Remove duplicates introduced by normalization
    data = data.drop_duplicates()

    return data.reset_index(drop=True)
