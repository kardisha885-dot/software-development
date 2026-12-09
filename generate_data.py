import numpy as np
import pandas as pd

from pathlib import Path


def generate_dataset(topic="crime", n=300):
    """
    Generate a reproducible simulated dataset.

    Parameters:
        topic (str): Crime or healthcare.
        n (int): Number of original records.

    Returns:
        pandas.DataFrame: Simulated dataset.
    """

    rng = np.random.default_rng(42)

    cities = [
        "Kolkata",
        "Delhi",
        "Mumbai",
        "Shillong",
        "Bengaluru"
    ]

    if topic == "crime":

        data = pd.DataFrame({
            "Record_ID": range(1, n + 1),

            "City": rng.choice(cities, n),

            "Year": rng.choice(
                [2022, 2023, 2024, 2025], n
            ),

            "Crime_Type": rng.choice(
                [
                    "Theft",
                    "Robbery",
                    "Cybercrime",
                    "Fraud",
                    "Assault"
                ], n
            ),

            "Cases_Reported": rng.integers(10, 500, n),

            "Arrests": np.zeros(n, dtype=int),

            "Response_Time": rng.integers(5, 120, n),

            "Severity": rng.choice(
                ["Low", "Medium", "High"], n
            )
        })

        data["Arrests"] = (
            data["Cases_Reported"] *
            rng.uniform(0.1, 0.9, n)
        ).astype(int)

        numeric_column = "Response_Time"
        category_column = "Crime_Type"

    elif topic == "healthcare":

        data = pd.DataFrame({

            "Record_ID": range(1, n + 1),

            "City": rng.choice(cities, n),

            "Age": rng.integers(18, 85, n),

            "Gender": rng.choice(
                ["Male", "Female", "Other"], n
            ),

            "Disease": rng.choice(
                [
                    "Diabetes",
                    "Hypertension",
                    "Asthma",
                    "Malaria",
                    "Influenza"
                ], n
            ),

            "Treatment_Cost": rng.integers(
                500, 50000, n
            ),

            "Hospital_Stay": rng.integers(1, 20, n),

            "Outcome": rng.choice(
                [
                    "Recovered",
                    "Under Treatment",
                    "Referred"
                ], n
            )
        })

        numeric_column = "Treatment_Cost"
        category_column = "Disease"

    else:

        raise ValueError("Invalid topic selected.")

    # Introduce missing numerical values
    data[numeric_column] = data[numeric_column].astype(float)
    data.loc[5:9, numeric_column] = np.nan

    # Introduce missing categorical values
    data.loc[15:19, category_column] = None

    # Introduce an inconsistent data type
    data[numeric_column] = data[numeric_column].astype(object)
    data.loc[25, numeric_column] = "Invalid"

    # Introduce five duplicate records
    data = pd.concat(
        [data, data.iloc[:5]],
        ignore_index=True
    )

    Path("data").mkdir(exist_ok=True)

    data.to_csv(
        f"data/{topic}_data.csv",
        index=False
    )

    data.to_json(
        f"data/{topic}_data.json",
        orient="records",
        indent=2
    )

    return data
