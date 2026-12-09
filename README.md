
# Python-Based Data Analysis and Reporting System

**Author:** Disha Kar

**Selected Topic:** Crime and Public Safety Data Analysis

## 1. Project Overview

This project is a modular Python application designed for automated data preprocessing, descriptive statistical analysis, visualization and report generation.

The application demonstrates how data science techniques can be used to analyze crime-related datasets and identify statistical patterns relevant to public safety research.

## 2. Objectives

- Automate data analysis.
- Improve dataset quality and consistency.
- Handle missing and duplicate records.
- Calculate descriptive statistics.
- Identify statistical patterns.
- Generate meaningful visualizations.
- Produce reproducible analytical reports.
- Ensure software reliability through unit testing.
- Maintain development history using Git and GitHub.

## 3. Practical Applications

- Analysis of crime patterns across different cities.
- Identification of frequently reported crime categories.
- Comparison of reported cases and arrests.
- Assessment of emergency response times.
- Analysis of crime severity distribution.
- Support for public safety research and policy analysis.
- Reduction of manual data processing errors.
- Support for data-driven decision-making.

## 4. Dataset

The application uses a simulated crime dataset containing 300 original records and eight attributes.

Five duplicate records, missing values and an invalid numerical value are deliberately introduced to demonstrate data preprocessing techniques.

The dataset is generated using a fixed random seed of 42 to ensure reproducibility.

### Dataset Characteristics

| Particular | Description |
|---|---|
| Raw Records | 305 |
| Expected Cleaned Records | 300 |
| Total Attributes | 8 |
| Duplicate Records Introduced | 5 |
| Missing Numerical Values | 5 |
| Missing Categorical Values | 5 |
| Invalid Numerical Values | 1 |
| Data Source | Simulated Dataset |
| Random Seed | 42 |
| File Formats | CSV and JSON |

### Dataset Attributes

| Attribute | Description |
|---|---|
| Record_ID | Unique identifier for each original record |
| City | City associated with the crime record |
| Year | Year of crime reporting |
| Crime_Type | Category of reported crime |
| Cases_Reported | Number of reported crime cases |
| Arrests | Number of arrests |
| Response_Time | Response time in minutes |
| Severity | Classification as Low, Medium or High |

## 5. Features

- CSV and JSON input.
- Data input validation.
- Missing value handling.
- Duplicate removal.
- Data type correction.
- Descriptive statistical analysis.
- Frequency distributions.
- Four graphical visualizations.
- Automated summary report generation.
- Twelve pytest unit tests.
- Git version control.
- Modular programming.
- Reproducible data analysis.

## 6. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| NumPy | Numerical and statistical calculations |
| pandas | Data manipulation and preprocessing |
| Matplotlib | Data visualization |
| pytest | Software testing |
| Google Colab | Development and execution |
| Jupyter Notebook | Analysis and demonstration |
| Git | Version control |
| GitHub | Repository hosting |

## 7. Software Development Life Cycle

### Requirements Analysis

Identification of the project objectives, dataset requirements, functional requirements and expected outputs.

### System Design

Development of a modular architecture consisting of independent components for data input, preprocessing, statistical analysis, visualization and reporting.

### Implementation

Development of the application using Python, NumPy, pandas and Matplotlib.

### Testing

Validation of application functions using pytest to identify errors and ensure reliability.

### Deployment

Execution of the application using Google Colab and publication of the project through GitHub.

## 8. System Architecture

Input Dataset (CSV or JSON)
        |
        v
Data Input and Validation
        |
        v
Data Preprocessing
        |
        v
Statistical Analysis
        |
        v
Data Visualization
        |
        v
Automated Report Generation
        |
        v
Output Directory

The graphical representation of the system architecture is available in:

output/system_architecture.png

## 9. Project Structure

```
data_analysis_project/
|
|-- data/
|-- output/
|-- tests/
|   |-- test_application.py
|
|-- generate_data.py
|-- preprocessing.py
|-- analysis.py
|-- visualization.py
|-- reporting.py
|-- main.py
|-- requirements.txt
|-- DESIGN.md
|-- VIRTUAL_ENVIRONMENT.md
|-- DATA_ETHICS.md
|-- FINAL_EVALUATION.md
|-- README.md
|-- Data_Analysis_Demonstration.ipynb
|-- .gitignore
```

## 10. Modular Programming

| Module | Function |
|---|---|
| generate_data.py | Generates simulated datasets |
| preprocessing.py | Imports, validates and cleans data |
| analysis.py | Performs statistical calculations |
| visualization.py | Generates graphical visualizations |
| reporting.py | Generates automated summary reports |
| main.py | Integrates and executes application modules |
| test_application.py | Performs software testing |

Modular programming improves code readability, maintainability, reusability and software testing.

## 11. Installation

### Create a Virtual Environment

```bash
python -m venv .venv
```

### Activate on Windows

```bash
.venv\Scripts\activate
```

### Activate on Linux or macOS

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

Google Colab provides a managed Python environment. Therefore, a separate virtual environment is not required when executing the application in Google Colab.

## 12. Generate Dataset

Generate the crime dataset using:

```bash
python -c "from generate_data import generate_dataset; generate_dataset('crime')"
```

The application also supports a simulated healthcare dataset:

```bash
python -c "from generate_data import generate_dataset; generate_dataset('healthcare')"
```

## 13. Run Application

Execute the crime data analysis application using:

```bash
python main.py --topic crime
```

## 14. Use External Dataset

```bash
python main.py --topic crime --file data/custom.csv
```

The external dataset must contain the eight attributes required by the selected topic.

Both CSV and JSON input formats are supported.

## 15. Data Preprocessing Methodology

The application performs the following data cleaning operations:

1. Identification and removal of duplicate records.
2. Replacement of missing numerical values with the median.
3. Replacement of missing categorical values with "Unknown".
4. Conversion of invalid numerical values into missing values before imputation.
5. Treatment of negative and infinite numerical values as invalid.
6. Removal of unnecessary whitespace in categorical attributes.
7. Correction of inconsistent numerical data types.
8. Export of cleaned data into a CSV file.

These operations improve the quality, consistency and reliability of the dataset before statistical analysis.

## 16. Statistical Analysis

The application uses NumPy and pandas to calculate descriptive statistics.

| Statistical Measure | Purpose |
|---|---|
| Mean | Calculates the average numerical value |
| Median | Identifies the central value |
| Standard Deviation | Measures variability in the dataset |
| Minimum | Identifies the lowest value |
| Maximum | Identifies the highest value |
| Total | Calculates the sum of numerical values |
| Frequency Distribution | Counts the occurrence of each category |

The statistical analysis is performed on the following numerical attributes:

- Cases Reported
- Arrests
- Response Time

Frequency distribution is calculated for different crime categories.

## 17. Data Visualization

The application generates four graphical visualizations using Matplotlib.

### Bar Chart

Displays the frequency of different crime categories.

### Pie Chart

Represents the distribution of crime severity.

### Histogram

Displays the distribution of response times.

### Horizontal Bar Chart

Compares average reported crime cases across different cities.

These visualizations help identify statistical patterns, distributions and differences within the simulated dataset.

## 18. Software Testing and Validation

The application includes twelve unit tests developed using the pytest framework.

| Test Number | Test Case |
|---|---|
| 1 | Valid CSV input |
| 2 | Missing numerical values |
| 3 | Duplicate records |
| 4 | Invalid numerical data |
| 5 | Invalid file path |
| 6 | Accuracy of statistical calculations |
| 7 | Frequency distribution |
| 8 | Empty dataset |
| 9 | Valid JSON input |
| 10 | Invalid negative values |
| 11 | Missing categorical values |
| 12 | Completely invalid numerical column |

### Execute Unit Tests

```bash
python -m pytest tests/ -v
```

Software testing improves application reliability, identifies programming errors and validates statistical calculations.

The actual testing results are stored in:

output/test_results.txt

## 19. Git and GitHub Version Control

Git is used to maintain the development history of the application.

The project uses meaningful commits covering:

- Requirements analysis and system design.
- Dataset generation.
- Data preprocessing and validation.
- Statistical analysis and visualization.
- Application integration and report generation.
- Software testing.
- Project documentation.
- Final application evaluation.

### Branching Strategy

The project uses two branches:

- main: Contains the integrated application.
- development: Contains the implementation commits for application modules.

The development branch is merged into the main branch to demonstrate the Git branching and merging process.

### Dependency Management

The requirements.txt file contains the required Python libraries and their versions.

This ensures consistent dependency installation and improves reproducibility.

## 20. Generated Outputs

| Output File | Description |
|---|---|
| cleaned_data.csv | Processed dataset |
| descriptive_statistics.csv | Statistical summary |
| frequency_distribution.csv | Category frequencies |
| system_architecture.png | System architecture diagram |
| 01_bar_chart.png | Crime category distribution |
| 02_pie_chart.png | Crime severity distribution |
| 03_histogram.png | Response time distribution |
| 04_city_comparison.png | City-wise comparison |
| summary_report.txt | Automated analytical report |
| test_results.txt | Software testing results |
| testing_explanation.txt | Importance of software testing |
| git_history.txt | Git commit history |

## 21. Interpretation of Results

The application identifies the most frequently occurring crime categories in the simulated dataset.

The descriptive statistics provide information about reported crime cases, arrests and response times.

The city-wise comparison demonstrates differences in average reported cases across simulated geographical groups.

The crime severity distribution demonstrates the proportion of records classified as Low, Medium and High severity.

The aggregate arrest-to-case ratio demonstrates the relationship between the total number of simulated arrests and reported cases. It should not be interpreted as a conviction rate or an official crime clearance rate.

These findings are illustrative and do not represent actual crime statistics.

## 22. Reproducibility

The application ensures reproducibility through:

- A fixed random seed of 42.
- Documented software dependencies.
- Reusable Python modules.
- Standardized preprocessing methods.
- Automated statistical calculations.
- Software testing.
- Git version control.
- Detailed project documentation.

The included Jupyter Notebook demonstrates the complete data analysis workflow.

## 23. Data Ethics

The dataset is simulated and does not contain actual personally identifiable information.

Publicly available datasets must be used according to applicable licensing and attribution requirements.

Actual crime-related datasets may contain sensitive information that requires appropriate protection.

Statistical findings should not be used to stigmatize individuals, communities, cities or demographic groups.

The findings of this project are illustrative and do not represent official crime statistics.

## 24. Legal and Ethical Considerations

### Right to Privacy

Personal information must be handled consistently with the constitutional right to privacy recognized under Article 21 of the Constitution of India.

### Data Protection

The processing of actual digital personal data must comply with applicable provisions of the Digital Personal Data Protection Act, 2023.

### Data Anonymization

Personally identifiable information should be removed or appropriately protected before analyzing real-world datasets.

### Non-Discrimination

Crime statistics should not be used to discriminate against or stigmatize individuals, communities or geographical regions.

### Data Licensing

Public datasets must be used according to their applicable licensing, attribution and usage requirements.

### Transparency and Accountability

Data sources, preprocessing methods, statistical techniques and analytical limitations should be clearly documented.

### Responsible Interpretation

Statistical correlation does not establish causation or individual criminal liability.

The present project uses simulated data and does not process actual personal information.

## 25. Limitations

- The application uses simulated data rather than actual crime records.
- The findings cannot represent real-world crime conditions.
- The application performs descriptive rather than predictive analysis.
- Statistical relationships do not establish causation.
- Median imputation may affect the original distribution of numerical attributes.
- The accuracy of the results depends on the quality of the input dataset.
- City-wise averages do not account for population differences.
- The application does not currently provide an interactive dashboard.

## 26. Future Improvements

- Integration with verified National Crime Records Bureau (NCRB) datasets.
- Development of interactive dashboards using Streamlit or Plotly.
- Introduction of time-series analysis to examine crime trends.
- Integration of geographical information systems for spatial analysis.
- Implementation of machine learning techniques for statistical pattern identification.
- Improved data validation and error-handling mechanisms.
- Automated generation of downloadable PDF reports.
- Implementation of data security and access control mechanisms.
- Integration with verified public safety information systems.
- Introduction of population-adjusted crime rates for meaningful geographical comparisons.

## 27. Conclusion

The Python-Based Data Analysis and Reporting System demonstrates the practical application of software development and data science principles in crime and public safety analysis.

The project integrates data preprocessing, descriptive statistics, visualization, automated reporting, software testing, version control and documentation within a modular application.

It demonstrates the importance of reproducibility, software reliability, data privacy and responsible statistical interpretation.

The application provides a foundation for future research involving verified crime datasets and data-driven public safety analysis.

---

**Developed by:** Disha Kar

**Programme:** B.S. LL.B. (Data Science)

**Institution:** National Law University Meghalaya
 
