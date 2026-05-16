import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd

# Load the dataset
data = pd.read_csv('Data/education_data.csv')

# Display the first few rows of the dataset
print(data.head())

# Check for missing values
print(data.info())

# Summary statistics for grades
print(data[['HSC', 'SSC', 'Last', 'Overall']].describe())

# Analyze performance based on department
department_performance = data.groupby('Department')['Overall'].mean().sort_values(ascending=False)
print(department_performance)

# Analyze impact of gaming on overall performance
gaming_impact = data.groupby('Gaming')['Overall'].mean().sort_values(ascending=False)
print(gaming_impact)

# Analyze impact of gaming and gender on overall performance
gaming_gender_impact = data.groupby(['Gaming', 'Gender'])['Overall'].mean().sort_values(ascending=False)
print(gaming_gender_impact)

# Analyze impact of income on overall performance
income_impact = data.groupby('Income')['Overall'].mean().sort_values(ascending=False)
print(income_impact)

# Correlation analysis between high school grades and overall performance
correlation_overall = data[['HSC', 'SSC', 'Overall']].corr()
print(f'Correlation between HSC and Overall: {correlation_overall}')

# Visualize the distribution of overall performance
plt.figure(figsize=(20, 6))
sns.histplot(data['Overall'], bins='fd', kde=True)
plt.title('Distribution of Overall Performance')
plt.xlabel('Overall Performance')
plt.ylabel('Frequency')
plt.show()

# Visualize the relationship between department and overall performance
plt.figure(figsize=(20, 6))
sns.barplot(x='Department', y='Overall', data=data)
plt.title('Overall Performance by Department')
plt.xlabel('Department')
plt.xticks(rotation=30)
plt.ylabel('Overall Performance')
plt.show()

# Calculate the P value for the impact of gaming on overall performance
# Group the data by gaming and overall performance
gaming_groups = data.groupby('Gaming')['Overall'].apply(list)

# Perform an Anova test to compare the means of the groups
f_statistic, p_value = stats.f_oneway(*gaming_groups)
print(f'F-statistic: {f_statistic}, P-value: {p_value}')

# Perform Tukey's HSD test for multiple comparisons
# endog is the dependent variable (Overall performance), groups is the independent variable (Gaming)
tukey_result = pairwise_tukeyhsd(endog=data['Overall'], groups=data['Gaming'], alpha=0.05)
print(tukey_result)

# Calculate the P value for the impact of department on overall performance
# Group the data by department and overall performance
department_performance_groups = data.groupby('Department')['Overall'].apply(list)

# Perform an Anova test to compare the means of the groups
f_statistic_dept, p_value_dept = stats.f_oneway(*department_performance_groups)
print(f'F-statistic: {f_statistic_dept}, P-value: {p_value_dept}')

# Perform Tukey's HSD test for multiple comparisons
tukey_result_dept = pairwise_tukeyhsd(endog=data['Overall'], groups=data['Department'], alpha=0.05)
print(tukey_result_dept)

# Visualize the relationship between department and overall performance with a point plot
plt.figure(figsize=(20, 6))
sns.pointplot(x='Department', y='Overall', data=data, join=False)
plt.title('Overall Performance by Department')
plt.xlabel('Department')
plt.xticks(rotation=30)
plt.ylabel('Overall Performance')
plt.show()

# Filter for departments with more than 10 students
counts = data['Department'].value_counts()
top_depts = counts[counts > 10].index
filtered_data = data[data['Department'].isin(top_depts)]

# Re-run ANOVA and Tukey on just these groups
filtered_dept_groups = filtered_data.groupby('Department')['Overall'].apply(list)
f_statistic_filtered, p_value_filtered = stats.f_oneway(*filtered_dept_groups)
print(f'Filtered F-statistic: {f_statistic_filtered}, Filtered P-value: {p_value_filtered}')

tukey_result_filtered = pairwise_tukeyhsd(endog=filtered_data['Overall'], groups=filtered_data['Department'], alpha=0.05)
print(tukey_result_filtered)