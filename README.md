Consumer Lending Risk Insights Through Data-Driven Analytics
Project Overview
This project focuses on analysing consumer lending data to identify factors associated with loan default risk. Using Python and statistical analysis, the project explores applicant information, previous loan applications, financial characteristics, and repayment-related patterns.

The objective is to generate meaningful insights that can help financial institutions understand customer risk profiles and make better-informed lending decisions.
Project Objectives
- Analyse consumer loan applicant data.
- Identify factors associated with loan defaults.
- Understand customer financial and demographic patterns.
- Analyse previous loan application history.
- Perform statistical hypothesis testing.
- Identify relationships between income, credit amount, and default risk.
- Generate business insights and recommendations.
Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Statsmodels
- Google Colab
Datasets
This project uses three datasets:
Dataset	Description
credit_risk_applicants.csv	Consumer loan applicant information
credit_risk_previous_loans.csv	Previous loan application records
credit_risk_metadata.csv	Dataset metadata and column descriptions


Project Workflow
1. Data Loading and Inspection
- Load all three CSV datasets.
- Examine dataset dimensions and structure.
- Understand column names and data types.
- Analyse missing values and duplicate records.
2. Data Cleaning and Preparation
- Handle missing and invalid values.
- Identify duplicate records.
- Convert day-based values into meaningful years.
- Create additional analytical features.
- Prepare datasets for exploratory analysis.
3. Exploratory Data Analysis (EDA)
Analyse important factors such as:
- Customer income
- Credit amount
- Annuity amount
- Customer age
- Employment duration
- Education level
- Occupation type
- Housing type
- External credit scores
4. Loan Default Analysis
- Analyse default and non-default customers.
- Compare default rates across income groups.
- Study default patterns across age groups.
- Examine the relationship between education and loan defaults.
- Analyse previous loan rejection history.
- Identify important financial risk indicators.
5. Previous Loan Analysis
- Analyse previous loan application statuses.
- Identify refused loan applications.
- Calculate previous loan counts per applicant.
- Examine loan purposes and credit amounts.
- Study previous loan history and current default patterns.
6. Statistical Analysis
Statistical techniques used in this project:
- Independent Samples T-Test
- Chi-Square Test
- Two-Proportion Z-Test
- One-Way ANOVA
- One-Sample Proportion Z-Test
- Pearson Correlation
- Spearman Correlation
- Levene's Test
- Variance Analysis
7. Data Visualization
Visualizations include:
- Distribution plots
- Box plots
- Count plots
- Bar charts
- Scatter plots
- Correlation heatmaps
- Default rate comparisons
Key Business Insights
The analysis is designed to identify:
- Financial characteristics associated with loan defaults.
- Differences in default rates across customer segments.
- Relationships between income and credit amounts.
- Patterns in previous loan rejection history.
- Potential indicators of customer repayment risk.
- Areas where financial institutions can improve risk assessment.
Business Recommendations
Based on the analysis, financial institutions can consider:
1. Verifying applicant income and repayment capacity.
2. Reviewing external credit scores.
3. Analysing previous loan application history.
4. Evaluating employment stability.
5. Monitoring customers with previous loan rejections.
6. Assessing credit-to-income and annuity-to-income ratios.
7. Using multiple relevant risk factors instead of relying on a single attribute.
Repository Structure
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
Note: Dataset files are not included unless redistribution is permitted.
Installation
Install the required Python libraries:
pip install pandas numpy matplotlib seaborn scipy statsmodels
How to Run
1. Clone this repository.
2. Install the required libraries.
3. Upload or place the three CSV datasets in the expected location.
4. Update dataset paths in the Python script if required.
5. Run the analysis using Google Colab or Jupyter Notebook.
Project Outcome
This project demonstrates practical experience in:
- Data cleaning and preprocessing
- Exploratory Data Analysis
- Statistical hypothesis testing
- Data visualization
- Financial risk analysis
- Business insight generation
Future Improvements
- Develop machine learning models for loan default prediction.
- Compare classification algorithms.
- Evaluate models using precision, recall, F1-score, and ROC-AUC.
- Build an interactive risk analytics dashboard.
- Implement explainable AI techniques for model interpretation.
Disclaimer
This project is developed for educational and analytical purposes. The findings should not be used as the sole basis for real-world credit approval decisions.
