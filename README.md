# Python-Based Data Analysis and Reporting System

Author: Disha Kar

## Project Overview

A modular Python application for automated data
preprocessing, descriptive statistics, visualization
and report generation.

## Selected Topic

CRIME DATA ANALYSIS

## Objectives

- Automate data analysis.
- Improve dataset quality.
- Calculate descriptive statistics.
- Identify statistical patterns.
- Generate meaningful charts.
- Produce reproducible analytical reports.

## Dataset

The application uses a simulated dataset containing
300 original records and eight attributes.

Five duplicate records, missing values and an invalid
numerical value are deliberately introduced to
demonstrate data preprocessing.

The dataset is generated using a fixed random seed of 42.

## Features

- CSV and JSON input
- Missing value handling
- Duplicate removal
- Data type correction
- Descriptive statistics
- Frequency distributions
- Four visualizations
- Automated summary report
- Twelve pytest unit tests
- Git version control

## Technologies

Python, NumPy, pandas, Matplotlib, pytest,
Google Colab, Git and GitHub.

## Project Structure

data_analysis_project/
    data/
    output/
    tests/
        test_application.py
    generate_data.py
    preprocessing.py
    analysis.py
    visualization.py
    reporting.py
    main.py
    requirements.txt
    DESIGN.md
    VIRTUAL_ENVIRONMENT.md
    README.md
    Data_Analysis_Demonstration.ipynb
    .gitignore

## Installation

Create a virtual environment:

    python -m venv .venv

Activate on Windows:

    .venv\Scripts\activate

Activate on Linux or macOS:

    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

## Generate Dataset

Crime:

    python -c "from generate_data import generate_dataset; generate_dataset('crime')"

Healthcare:

    python -c "from generate_data import generate_dataset; generate_dataset('healthcare')"

## Run Application

    python main.py --topic crime

## Use External Dataset

    python main.py --topic crime --file data/custom.csv

The external dataset must contain the eight attributes
required by the selected topic.

## Execute Unit Tests

    python -m pytest tests/ -v

## Generated Outputs

- cleaned_data.csv
- descriptive_statistics.csv
- frequency_distribution.csv
- system_architecture.png
- 01_bar_chart.png
- 02_pie_chart.png
- 03_histogram.png
- 04_city_comparison.png
- summary_report.txt
- test_results.txt

## Reproducibility

The application uses a fixed random seed, documented
dependencies and reusable Python modules.

The included Jupyter Notebook demonstrates the complete
data analysis workflow.

## Data Ethics

The dataset is simulated and does not contain actual
personal information.

Publicly available data must be used according to its
applicable licence and attribution requirements.

Actual healthcare and crime data may contain sensitive
information and should be anonymized and protected.

The results should not be used to stigmatize individuals,
communities, cities or demographic groups.

The findings are illustrative and do not represent
official crime or healthcare statistics.

## Limitation

The application uses simulated data and descriptive
statistics. It cannot establish real-world causal
relationships.

## Future Improvement

The application may be extended using verified public
datasets and interactive dashboards.
