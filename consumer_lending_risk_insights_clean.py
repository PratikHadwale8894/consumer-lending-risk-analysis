import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from scipy.stats import ttest_ind
from scipy.stats import chi2_contingency
from scipy.stats import f_oneway
from scipy.stats import pearsonr
from scipy.stats import spearmanr
from scipy.stats import levene
from scipy.stats import probplot
from scipy.stats import f

from statsmodels.stats.proportion import proportions_ztest

applicants = pd.read_csv('/content/credit_risk_applicants.csv')
applicants.head()

previous = pd.read_csv('/content/credit_risk_previous_loans.csv')
previous.head()

metadata = pd.read_csv('/content/credit_risk_metadata.csv')
metadata.head()

applicants.shape

previous.shape

metadata.shape

applicants.head()

applicants.tail()

applicants.info()

applicants.describe()

applicants.describe(include='object')

applicants.columns

metadata.head(20)

applicants['TARGET'].unique()

applicants['CODE_GENDER'].unique()

applicants['NAME_EDUCATION_TYPE'].unique()

applicants.isnull().sum()

applicants.isnull().sum() / len(applicants) * 100

previous.isnull().sum()

metadata.isnull().sum()

applicants.duplicated().sum()

previous.duplicated().sum()

applicants['TARGET'].value_counts()

applicants['TARGET'].value_counts(normalize=True) * 100

applicants['DAYS_EMPLOYED'].describe()

applicants[applicants['DAYS_EMPLOYED'] > 0]

applicants['AGE'] = -applicants['DAYS_BIRTH'] / 365.25
applicants[['DAYS_BIRTH', 'AGE']].head()

applicants['EMPLOYMENT_YEARS'] = -applicants['DAYS_EMPLOYED'] / 365.25
applicants.loc[applicants['DAYS_EMPLOYED'] > 0, 'EMPLOYMENT_YEARS'] = np.nan
applicants[['DAYS_EMPLOYED', 'EMPLOYMENT_YEARS']].head()

df = applicants.copy()
df.head()

Q1 = df['AMT_INCOME_TOTAL'].quantile(0.25)
Q3 = df['AMT_INCOME_TOTAL'].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[
    (df['AMT_INCOME_TOTAL'] < lower) |
    (df['AMT_INCOME_TOTAL'] > upper)
]
outliers.shape

sns.boxplot(y=df['AMT_INCOME_TOTAL'])
plt.title('Income Outliers')
plt.show()

df['CREDIT_INCOME_RATIO'] = df['AMT_CREDIT'] / df['AMT_INCOME_TOTAL']
df[['AMT_CREDIT', 'AMT_INCOME_TOTAL', 'CREDIT_INCOME_RATIO']].head()

df['ANNUITY_INCOME_RATIO'] = df['AMT_ANNUITY'] / df['AMT_INCOME_TOTAL']
df[['AMT_ANNUITY', 'AMT_INCOME_TOTAL', 'ANNUITY_INCOME_RATIO']].head()

sns.histplot(df['AMT_INCOME_TOTAL'].dropna())
plt.title('Income Distribution')
plt.xlabel('Annual Income')
plt.ylabel('Number of Customers')
plt.show()

sns.histplot(df['AMT_CREDIT'].dropna())
plt.title('Credit Amount Distribution')
plt.xlabel('Credit Amount')
plt.show()

sns.histplot(df['AGE'].dropna())
plt.title('Age Distribution')
plt.xlabel('Age in Years')
plt.show()

sns.histplot(df['AMT_ANNUITY'].dropna())
plt.title('Annuity Distribution')
plt.show()

sns.countplot(y=df['NAME_EDUCATION_TYPE'])
plt.title('Education Distribution')
plt.show()

sns.histplot(df['EMPLOYMENT_YEARS'].dropna())
plt.title('Employment Years Distribution')
plt.show()

sns.countplot(x=df['CODE_GENDER'])
plt.title('Gender Distribution')
plt.show()

sns.countplot(y=df['NAME_FAMILY_STATUS'])
plt.title('Family Status Distribution')
plt.show()

sns.countplot(x=df['CNT_CHILDREN'])
plt.title('Number of Children')
plt.show()

sns.boxplot(x='TARGET', y='AMT_CREDIT', data=df)
plt.title('Credit Amount vs Default')
plt.show()

sns.boxplot(x='TARGET', y='AMT_INCOME_TOTAL', data=df)
plt.title('Income vs Default')
plt.show()

df['INCOME_GROUP'] = pd.qcut(
    df['AMT_INCOME_TOTAL'],
    4,
    duplicates='drop'
)
income_default = df.groupby('INCOME_GROUP', observed=True)['TARGET'].mean() * 100
income_default

income_default.plot(kind='bar')
plt.title('Default Rate by Income Group')
plt.ylabel('Default Rate (%)')
plt.show()

housing = df.groupby('NAME_HOUSING_TYPE')['TARGET'].mean() * 100
housing

housing.plot(kind='bar')
plt.title('Default Rate by Housing Type')
plt.ylabel('Default Rate (%)')
plt.show()

occupation = df.groupby('OCCUPATION_TYPE')['TARGET'].mean() * 100
occupation

occupation.plot(kind='bar')
plt.title('Default Rate by Occupation')
plt.ylabel('Default Rate (%)')
plt.xticks(rotation=90)
plt.show()

sns.boxplot(x='TARGET', y='EXT_SOURCE_1', data=df)
plt.title('External Score 1 vs Default')
plt.show()

df['AGE_GROUP'] = pd.cut(
    df['AGE'],
    bins=[0, 25, 35, 45, 55, 100]
)
age_default = df.groupby('AGE_GROUP', observed=True)['TARGET'].mean() * 100
age_default

age_default.plot(kind='bar')
plt.title('Default Rate by Age Group')
plt.ylabel('Default Rate (%)')
plt.show()

education = df.groupby('NAME_EDUCATION_TYPE')['TARGET'].mean() * 100
education

education.plot(kind='bar')
plt.title('Default Rate by Education')
plt.ylabel('Default Rate (%)')
plt.show()

gender = df.groupby('CODE_GENDER')['TARGET'].mean() * 100
gender

gender.plot(kind='bar')
plt.title('Default Rate by Gender')
plt.ylabel('Default Rate (%)')
plt.show()

sns.scatterplot(
    x='AMT_INCOME_TOTAL',
    y='AMT_CREDIT',
    hue='TARGET',
    data=df.sample(min(5000, len(df)), random_state=42)
)
plt.title('Income vs Credit Amount vs Default')
plt.show()

sns.barplot(
    x='OCCUPATION_TYPE',
    y='AGE',
    hue='TARGET',
    data=df
)
plt.title('Age vs Occupation vs Default')
plt.xticks(rotation=90)
plt.show()

housing_score = df.groupby('NAME_HOUSING_TYPE')[
    ['EXT_SOURCE_1', 'EXT_SOURCE_2', 'EXT_SOURCE_3']
].mean()
housing_score

sns.heatmap(housing_score, annot=True)
plt.title('Housing Type vs External Scores')
plt.show()

sns.scatterplot(
    x='AMT_INCOME_TOTAL',
    y='AMT_CREDIT',
    size='AMT_ANNUITY',
    hue='TARGET',
    data=df.sample(min(3000, len(df)), random_state=42)
)
plt.title('Income, Credit and Annuity Analysis')
plt.show()

columns = [
    'TARGET',
    'AGE',
    'AMT_INCOME_TOTAL',
    'AMT_CREDIT',
    'AMT_ANNUITY',
    'AMT_GOODS_PRICE',
    'EMPLOYMENT_YEARS',
    'EXT_SOURCE_1',
    'EXT_SOURCE_2',
    'EXT_SOURCE_3'
]
correlation = df[columns].corr()
correlation

sns.heatmap(correlation, annot=True, cmap='coolwarm')
plt.title('Correlation Matrix')
plt.show()

correlation['TARGET'].sort_values()

data = df[['AMT_INCOME_TOTAL', 'AMT_CREDIT']].dropna()
r, p = pearsonr(data['AMT_INCOME_TOTAL'], data['AMT_CREDIT'])
r

p

data = df[['AMT_INCOME_TOTAL', 'AMT_CREDIT']].dropna()
r, p = spearmanr(data['AMT_INCOME_TOTAL'], data['AMT_CREDIT'])
r

p

previous['NAME_CONTRACT_STATUS'].value_counts()

sns.countplot(x='NAME_CONTRACT_STATUS', data=previous)
plt.title('Previous Loan Status')
plt.xticks(rotation=45)
plt.show()

loan_count = previous.groupby('SK_ID_CURR').size()
loan_count.head()

loan_count[loan_count > 3]

rejected = previous[previous['NAME_CONTRACT_STATUS'] == 'Refused']
rejected.head()

rejection_count = rejected.groupby('SK_ID_CURR').size()
rejection_count.head()

previous.groupby('NAME_CONTRACT_STATUS')['AMT_CREDIT'].mean()

previous.groupby('NAME_CONTRACT_STATUS')[
    ['AMT_APPLICATION', 'AMT_CREDIT']
].mean()

previous['NAME_CASH_LOAN_PURPOSE'].value_counts().head(15)

sns.histplot(previous['CNT_PAYMENT'].dropna())
plt.title('Previous Loan Installments')
plt.xlabel('Number of Installments')
plt.show()

sns.histplot(previous['RATE_INTEREST_PRIMARY'].dropna())
plt.title('Previous Loan Interest Rate')
plt.show()

sns.histplot(previous['DAYS_DECISION'].dropna())
plt.title('Previous Loan Decision Days')
plt.show()

df['REJECTION_COUNT'] = df['SK_ID_CURR'].map(rejection_count)
df['REJECTION_COUNT'] = df['REJECTION_COUNT'].fillna(0)
df['HAS_REJECTION'] = 0
df.loc[df['REJECTION_COUNT'] > 0, 'HAS_REJECTION'] = 1
df[['SK_ID_CURR', 'REJECTION_COUNT', 'HAS_REJECTION']].head()

df.groupby('HAS_REJECTION')['TARGET'].mean() * 100

sns.barplot(x='HAS_REJECTION', y='TARGET', data=df)
plt.title('Previous Rejection vs Current Default')
plt.xlabel('Previous Rejection (0 = No, 1 = Yes)')
plt.ylabel('Default Rate')
plt.show()

default_income = df[df['TARGET'] == 1]['AMT_INCOME_TOTAL'].dropna()
non_default_income = df[df['TARGET'] == 0]['AMT_INCOME_TOTAL'].dropna()

t_stat, p_value = ttest_ind(
    default_income,
    non_default_income,
    equal_var=False,
    alternative='less'
)
t_stat

p_value

default_income.mean()

non_default_income.mean()

table = pd.crosstab(df['CODE_GENDER'], df['TARGET'])
table

chi, p, dof, expected = chi2_contingency(table)
chi

p

expected

table = pd.crosstab(df['NAME_EDUCATION_TYPE'], df['TARGET'])
table

chi, p, dof, expected = chi2_contingency(table)
chi

p

expected

group1 = df[df['HAS_REJECTION'] == 1]['TARGET']
group2 = df[df['HAS_REJECTION'] == 0]['TARGET']

success = [group1.sum(), group2.sum()]
total = [len(group1), len(group2)]

z_stat, p_value = proportions_ztest(
    success,
    total,
    alternative='larger'
)
z_stat

p_value

group1.mean()

group2.mean()

df['NAME_EDUCATION_TYPE'].value_counts()

group1 = df[
    df['NAME_EDUCATION_TYPE'] == 'Higher education'
]['AMT_INCOME_TOTAL'].dropna()

group2 = df[
    df['NAME_EDUCATION_TYPE'] == 'Secondary / secondary special'
]['AMT_INCOME_TOTAL'].dropna()

group3 = df[
    df['NAME_EDUCATION_TYPE'] == 'Incomplete higher'
]['AMT_INCOME_TOTAL'].dropna()

f_stat, p_value = f_oneway(group1, group2, group3)
f_stat

p_value

benchmark = 0.08
defaults = df['TARGET'].sum()
total = len(df)

z_stat, p_value = proportions_ztest(
    defaults,
    total,
    value=benchmark,
    alternative='two-sided'
)
z_stat

p_value

df['TARGET'].mean()

score_default = df[df['TARGET'] == 1]['EXT_SOURCE_1'].dropna()
score_non_default = df[df['TARGET'] == 0]['EXT_SOURCE_1'].dropna()

t_stat, p_value = ttest_ind(
    score_default,
    score_non_default,
    equal_var=False
)
t_stat

p_value

score_default.mean()

score_non_default.mean()

income1 = df[df['TARGET'] == 1]['AMT_INCOME_TOTAL'].dropna()
income0 = df[df['TARGET'] == 0]['AMT_INCOME_TOTAL'].dropna()

f_stat = income1.var() / income0.var()
df1 = len(income1) - 1
df2 = len(income0) - 1

p_value = 2 * min(
    f.cdf(f_stat, df1, df2),
    f.sf(f_stat, df1, df2)
)
f_stat

p_value

stat, p_value = levene(income1, income0)
stat

p_value

probplot(
    income1.sample(min(1000, len(income1)), random_state=42),
    dist='norm',
    plot=plt
)
plt.title('Normality Check of Defaulter Income')
plt.show()

default_rate = df['TARGET'].mean() * 100
default_rate

df.groupby('TARGET')['AMT_INCOME_TOTAL'].mean()

df.groupby('TARGET')['AGE'].mean()

df.groupby('TARGET')['AMT_CREDIT'].mean()

df.groupby('TARGET')[
    ['EXT_SOURCE_1', 'EXT_SOURCE_2', 'EXT_SOURCE_3']
].mean()

df.groupby('TARGET')['AMT_ANNUITY'].mean()

df.shape

df['TARGET'].value_counts()

df['TARGET'].value_counts(normalize=True) * 100

df[['AMT_INCOME_TOTAL', 'AMT_CREDIT', 'AMT_ANNUITY', 'AGE']].describe()

recommendations = [
    "Verify customer income before approving loans.",
    "Check external credit scores.",
    "Review previous loan repayment history.",
    "Check customer affordability before approving credit.",
    "Verify employment stability.",
    "Analyse customer risk categories.",
    "Monitor customers with previous loan rejections.",
    "Regularly monitor loan default rates.",
    "Avoid unfair rejection based only on demographic details.",
    "Make loan approval decisions using multiple risk factors."
]
recommendations
