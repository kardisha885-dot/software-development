import matplotlib.pyplot as plt

from pathlib import Path


def save_chart(filename, output_dir):
    """
    Save a chart to the output directory.

    Parameters:
        filename (str): Chart filename.
        output_dir (str): Destination directory.
    """

    plt.tight_layout()

    plt.savefig(
        Path(output_dir) / filename,
        dpi=150,
        bbox_inches="tight"
    )

    plt.close()


def generate_visualizations(
    data,
    topic,
    output_dir="output"
):
    """
    Generate four meaningful charts.

    Parameters:
        data (pandas.DataFrame): Cleaned dataset.
        topic (str): Analysis topic.
        output_dir (str): Destination directory.

    Returns:
        list: Generated chart filenames.
    """

    Path(output_dir).mkdir(
        parents=True,
        exist_ok=True
    )

    if topic == "crime":

        category = "Crime_Type"
        numerical = "Cases_Reported"
        distribution = "Response_Time"
        status = "Severity"

        distribution_label = "Response Time (Minutes)"
        numerical_label = "Reported Cases"

    elif topic == "healthcare":

        category = "Disease"
        numerical = "Treatment_Cost"
        distribution = "Age"
        status = "Outcome"

        distribution_label = "Age (Years)"
        numerical_label = "Treatment Cost (INR)"

    else:

        raise ValueError("Invalid topic.")

    # CHART 1: BAR CHART

    plt.figure(figsize=(10, 5))

    data[category].value_counts().plot(
        kind="bar",
        color="steelblue",
        edgecolor="black"
    )

    plt.title(
        f"Frequency Distribution of {category}"
    )

    plt.xlabel(category)
    plt.ylabel("Number of Records")
    plt.xticks(rotation=30)
    plt.grid(axis="y", alpha=0.3)

    save_chart(
        "01_bar_chart.png",
        output_dir
    )

    # CHART 2: PIE CHART

    plt.figure(figsize=(7, 7))

    data[status].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title(
        f"Distribution of {status}"
    )

    plt.ylabel("")

    save_chart(
        "02_pie_chart.png",
        output_dir
    )

    # CHART 3: HISTOGRAM

    plt.figure(figsize=(10, 5))

    plt.hist(
        data[distribution],
        bins=15,
        color="mediumseagreen",
        edgecolor="black"
    )

    plt.title(
        f"Distribution of {distribution}"
    )

    plt.xlabel(distribution_label)
    plt.ylabel("Frequency")
    plt.grid(axis="y", alpha=0.3)

    save_chart(
        "03_histogram.png",
        output_dir
    )

    # CHART 4: CITY-WISE COMPARISON

    plt.figure(figsize=(10, 5))

    city_average = data.groupby(
        "City"
    )[numerical].mean().sort_values()

    city_average.plot(
        kind="barh",
        color="coral",
        edgecolor="black"
    )

    plt.title(
        f"City-wise Average {numerical_label}"
    )

    plt.xlabel(
        f"Average {numerical_label}"
    )

    plt.ylabel("City")

    save_chart(
        "04_city_comparison.png",
        output_dir
    )

    return [
        "01_bar_chart.png",
        "02_pie_chart.png",
        "03_histogram.png",
        "04_city_comparison.png"
    ]
