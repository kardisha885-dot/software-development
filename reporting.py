from pathlib import Path


def generate_report(
    raw_data,
    cleaned_data,
    statistics,
    frequencies,
    topic,
    output_dir="output"
):
    """
    Generate a summary report.

    Parameters:
        raw_data: Original dataset.
        cleaned_data: Processed dataset.
        statistics: Statistical summary.
        frequencies: Frequency distribution.
        topic: Selected analysis topic.
        output_dir: Destination directory.

    Returns:
        Path: Generated report location.
    """

    Path(output_dir).mkdir(
        parents=True,
        exist_ok=True
    )

    report = f"""
PYTHON-BASED DATA ANALYSIS AND REPORTING SYSTEM
==================================================

Topic: {topic.upper()} DATA ANALYSIS

1. DATASET INFORMATION
--------------------------------------------------

Original records: {len(raw_data)}

Processed records: {len(cleaned_data)}

Number of attributes: {len(cleaned_data.columns)}

Original duplicate records: {raw_data.duplicated().sum()}

Records removed: {len(raw_data) - len(cleaned_data)}

Original missing values: {raw_data.isna().sum().sum()}

Remaining missing values: {cleaned_data.isna().sum().sum()}

Remaining duplicates: {cleaned_data.duplicated().sum()}

2. DESCRIPTIVE STATISTICS
--------------------------------------------------

{statistics.to_string()}

3. FREQUENCY DISTRIBUTION
--------------------------------------------------

{frequencies.to_string()}

4. KEY FINDINGS
--------------------------------------------------

Most frequent category: {frequencies.idxmax()}

Highest frequency: {frequencies.max()}

Least frequent category: {frequencies.idxmin()}

Lowest frequency: {frequencies.min()}

5. VISUALIZATIONS
--------------------------------------------------

- Bar Chart
- Pie Chart
- Histogram
- City-wise Comparison Chart

6. DATA ETHICS
--------------------------------------------------

The dataset is simulated and does not contain actual
personally identifiable information.

The findings must not be treated as actual crime or
healthcare statistics.

7. LIMITATION
--------------------------------------------------

Simulated data cannot accurately represent real-world
conditions or establish causal relationships.

8. FUTURE IMPROVEMENT
--------------------------------------------------

The application may be extended using verified public
datasets and interactive dashboards.

9. CONCLUSION
--------------------------------------------------

The application successfully demonstrates data input,
preprocessing, statistical analysis, visualization
and automated report generation.
"""

    report_path = (
        Path(output_dir) / "summary_report.txt"
    )

    report_path.write_text(
        report,
        encoding="utf-8"
    )

    return report_path
