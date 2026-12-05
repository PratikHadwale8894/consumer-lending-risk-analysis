# Consumer Lending Risk Insights Through Data-Driven Analytics

## Project Overview

This project focuses on analysing consumer lending data to identify factors associated with loan default risk. Using Python and statistical analysis, the project explores applicant information, previous loan applications, financial characteristics, and repayment-related patterns.

The main objective is to generate meaningful insights that help financial institutions understand customer risk profiles and make better-informed lending decisions.

## Project Objectives

- Analyse consumer loan applicant data.
- Identify factors associated with loan defaults.
- Understand customer financial and demographic patterns.
- Analyse previous loan application history.
- Perform statistical hypothesis testing.
- Identify relationships between income, credit amount, and default risk.
- Generate business insights and recommendations.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Statsmodels
- Google Colab

## Datasets

This project uses three CSV datasets.

**1. credit_risk_applicants.csv**

Contains consumer loan applicant information, including financial details, demographic information, employment details, and loan-related attributes.

**2. credit_risk_previous_loans.csv**

Contains previous loan application records used to analyse historical loan behaviour and application statuses.

**3. credit_risk_metadata.csv**

Contains dataset metadata and column descriptions to help understand the available features.

## Project Workflow

### 1. Data Loading and Inspection

- Load all three CSV datasets.
- Examine dataset dimensions and structure.
- Understand column names and data types.
- Analyse missing values and duplicate records.

### 2. Data Cleaning and Preparation

- Handle missing and invalid values.
- Identify duplicate records.
- Convert day-based values into meaningful years.
- Create additional analytical features.
- Prepare datasets for exploratory analysis.

### 3. Exploratory Data Analysis (EDA)

Explore important financial and demographic factors such as customer income, credit amount, annuity amount, customer age, employment duration, education level, occupation type, housing type, and external credit scores.

### 4. Loan Default Analysis

- Analyse default and non-default customers.
- Compare default rates across income groups.
- Study default patterns across age groups.
- Examine the relationship between education and loan defaults.
- Analyse previous loan rejection history.
- Identify important financial risk indicators.

### 5. Previous Loan Analysis

- Analyse previous loan application statuses.
- Identify refused loan applications.
- Calculate previous loan counts per applicant.
- Examine loan purposes and credit amounts.
- Study previous loan history and current default patterns.

### 6. Statistical Analysis

The project uses statistical techniques to understand differences, relationships, and patterns in the lending data.

Statistical methods include:

- Independent Samples T-Test
- Chi-Square Test
- Two-Proportion Z-Test
- One-Way ANOVA
- One-Sample Proportion Z-Test
- Pearson Correlation
- Spearman Correlation
- Levene's Test
- Variance Analysis

### 7. Data Visualization

Different visualizations are used to understand the data and communicate analytical findings.

- Distribution plots
- Box plots
- Count plots
- Bar charts
- Scatter plots
- Correlation heatmaps
- Default rate comparisons

## Key Business Insights

The analysis aims to identify financial characteristics associated with loan defaults, differences in default rates across customer segments, relationships between income and credit amounts, patterns in previous loan rejection history, and potential indicators of customer repayment risk.

These findings can help financial institutions understand customer behaviour and identify areas where lending risk assessment can be improved.

## Business Recommendations

Based on the analysis, financial institutions can consider the following recommendations:

1. Verify applicant income and repayment capacity before approving loans.
2. Review external credit scores to understand customer creditworthiness.
3. Analyse previous loan application history.
4. Evaluate employment stability.
5. Monitor customers with previous loan rejections.
6. Assess credit-to-income and annuity-to-income ratios.
7. Consider multiple relevant risk factors instead of relying on a single attribute.

## Repository Structure

The project repository is organised as follows:

```text
consumer-lending-risk-analysis/
│
├── README.md
├── consumer_lending_risk_insights_clean.py
│
├── data/
│   ├── credit_risk_applicants.csv
│   ├── credit_risk_previous_loans.csv
│   └── credit_risk_metadata.csv
│
└── requirements.txt
```

**Note:** Dataset files are not included unless redistribution is permitted.

## Installation

Install the required Python libraries using the following command:

```bash
pip install pandas numpy matplotlib seaborn scipy statsmodels
```

## How to Run

1. Clone or download the project repository.
2. Install the required Python libraries.
3. Place the three CSV datasets in the appropriate location.
4. Update dataset file paths in the Python script if required.
5. Open the project using Google Colab or Jupyter Notebook.
6. Run the analysis step by step.

## Project Outcome

This project demonstrates practical experience in data cleaning and preprocessing, exploratory data analysis, statistical hypothesis testing, data visualization, financial risk analysis, and business insight generation.

It provides an understanding of how data analytics and statistical techniques can be applied to consumer lending data to study loan default patterns.

## Future Improvements

- Develop machine learning models for loan default prediction.
- Compare different classification algorithms.
- Evaluate models using precision, recall, F1-score, and ROC-AUC.
- Build an interactive risk analytics dashboard.
- Implement explainable AI techniques for model interpretation.

## Disclaimer

This project is developed for educational and analytical purposes. The findings should not be used as the sole basis for real-world credit approval decisions.

## Author

**Your Name**
