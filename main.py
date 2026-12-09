import argparse

from pathlib import Path

from preprocessing import load_data, clean_data

from analysis import (
    calculate_statistics,
    frequency_distribution
)

from visualization import generate_visualizations
from reporting import generate_report


def run_application(
    topic,
    file_path=None,
    output_dir="output"
):
    """
    Execute the complete data analysis workflow.

    Parameters:
        topic (str): Crime or healthcare.
        file_path (str): Optional dataset path.
        output_dir (str): Destination directory.

    Returns:
        tuple: Cleaned data, statistics and frequencies.
    """

    if topic == "crime":

        numeric_columns = [
            "Cases_Reported",
            "Arrests",
            "Response_Time"
        ]

        category = "Crime_Type"

        required_columns = [
            "Record_ID",
            "City",
            "Year",
            "Crime_Type",
            "Cases_Reported",
            "Arrests",
            "Response_Time",
            "Severity"
        ]

    elif topic == "healthcare":

        numeric_columns = [
            "Age",
            "Treatment_Cost",
            "Hospital_Stay"
        ]

        category = "Disease"

        required_columns = [
            "Record_ID",
            "City",
            "Age",
            "Gender",
            "Disease",
            "Treatment_Cost",
            "Hospital_Stay",
            "Outcome"
        ]

    else:

        raise ValueError("Invalid topic.")

    if file_path is None:

        file_path = f"data/{topic}_data.csv"

    Path(output_dir).mkdir(
        parents=True,
        exist_ok=True
    )

    # Step 1: Data input
    raw = load_data(file_path)

    missing_columns = [
        column for column in required_columns
        if column not in raw.columns
    ]

    if missing_columns:

        raise ValueError(
            f"Missing required attributes: {missing_columns}"
        )

    # Step 2: Data preprocessing
    cleaned = clean_data(
        raw,
        numeric_columns
    )

    # Step 3: Statistical analysis
    statistics = calculate_statistics(
        cleaned,
        numeric_columns
    )

    frequencies = frequency_distribution(
        cleaned,
        category
    )

    # Step 4: Export processed data
    cleaned.to_csv(
        Path(output_dir) / "cleaned_data.csv",
        index=False
    )

    statistics.to_csv(
        Path(output_dir) / "descriptive_statistics.csv"
    )

    frequencies.to_csv(
        Path(output_dir) / "frequency_distribution.csv"
    )

    # Step 5: Generate visualizations
    generate_visualizations(
        cleaned,
        topic,
        output_dir
    )

    # Step 6: Generate report
    generate_report(
        raw,
        cleaned,
        statistics,
        frequencies,
        topic,
        output_dir
    )

    print("Application executed successfully.")

    return cleaned, statistics, frequencies


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Data Analysis and Reporting System"
    )

    parser.add_argument(
        "--topic",
        choices=["crime", "healthcare"],
        default="crime"
    )

    parser.add_argument(
        "--file",
        default=None
    )

    parser.add_argument(
        "--output",
        default="output"
    )

    args = parser.parse_args()

    try:

        run_application(
            args.topic,
            args.file,
            args.output
        )

    except (ValueError, TypeError, OSError, KeyError) as error:

        parser.exit(
            1,
            f"Application error: {error}"
        )
