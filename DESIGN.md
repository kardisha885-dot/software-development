# Software Design Document

## 1. Problem Statement

Large datasets are difficult to analyze manually.
This application automates data preprocessing, statistical
analysis, visualization and report generation using Python.

## 2. Objectives

- Import datasets from CSV and JSON files.
- Identify and handle missing values.
- Remove duplicate records.
- Correct inconsistent data types.
- Calculate descriptive statistics.
- Generate meaningful visualizations.
- Produce automated summary reports.
- Ensure reliability through software testing.
- Ensure reproducibility through documentation.

## 3. Scope

The application performs descriptive analysis of simulated
crime and healthcare datasets containing 300 original records
and eight attributes.

## 4. Functional Requirements

1. Accept CSV and JSON files.
2. Validate input data.
3. Handle missing and duplicate records.
4. Correct inconsistent data types.
5. Calculate descriptive statistics.
6. Calculate frequency distributions.
7. Generate graphical visualizations.
8. Export processed data.
9. Generate summary reports.

## 5. Non-Functional Requirements

- Reliability: Accurate and consistent calculations.
- Usability: Simple execution procedure.
- Maintainability: Reusable and independent modules.
- Portability: Compatible with Python and Google Colab.
- Reproducibility: Fixed random seed and documented dependencies.
- Privacy: No actual personally identifiable information.

## 6. SDLC Stages

### Requirements Analysis

Identify the dataset, software requirements, expected
statistical operations and application outputs.

### System Design

Divide the application into independent modules for data
input, preprocessing, analysis, visualization and reporting.

### Implementation

Develop the application using Python, NumPy, pandas
and Matplotlib.

### Testing

Use pytest to validate important application functions
and identify software errors.

### Deployment

Execute the application in Google Colab and maintain
the project through Git and GitHub.

## 7. System Architecture

Input Dataset (CSV/JSON)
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
Visualization and Report Generation
          |
          v
Output Directory

## 8. Technical Specifications

Programming Language: Python 3
Development Environment: Google Colab
Libraries: NumPy, pandas, Matplotlib and pytest
Input Format: CSV or JSON
Dataset Size: 300 original records
Dataset Attributes: 8
Version Control: Git and GitHub
Output Formats: CSV, PNG and TXT
