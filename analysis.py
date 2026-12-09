import numpy as np
import pandas as pd


def calculate_statistics(data, numeric_columns):
    """
    Calculate descriptive statistics.

    Parameters:
        data (pandas.DataFrame): Cleaned dataset.
        numeric_columns (list): Numerical attributes.

    Returns:
        pandas.DataFrame: Statistical summary.
    """

    results = {}

    for column in numeric_columns:

        values = data[column].to_numpy(dtype=float)

        results[column] = {

            "Mean": np.mean(values),

            "Median": np.median(values),

            "Standard Deviation": (
                np.std(values, ddof=1)
                if len(values) > 1 else np.nan
            ),

            "Minimum": np.min(values),

            "Maximum": np.max(values),

            "Total": np.sum(values)
        }

    return pd.DataFrame(results).T.round(2)


def frequency_distribution(data, column):
    """
    Calculate the frequency distribution of a category.

    Parameters:
        data (pandas.DataFrame): Cleaned dataset.
        column (str): Categorical attribute.

    Returns:
        pandas.Series: Frequency distribution.
    """

    if column not in data.columns:

        raise ValueError(
            f"Column not found: {column}"
        )

    return data[column].value_counts()
