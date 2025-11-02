# Task 3 - Bivariate Analysis
# Dataset: https://www.kaggle.com/datasets/uciml/student-alcohol-consumption
# Dataset file name used: task3_clean.csv

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from joypy import joyplot

df = pd.read_csv('/content/task3_clean.csv')

# Bar Chart
plt.figure(figsize=(10, 6))
plt.bar(df['Industry'], df['Income'], color='skyblue')
plt.xlabel('Industry')
plt.ylabel('Income')
plt.title('Income by Industry')
plt.xticks(rotation=45)
plt.show()

# Kernel Density Plot
sns.kdeplot(data=df, x='Income', hue='Ethnicity', fill=True, common_norm=False)
plt.title('Grouped Kernel Density Plot for Income by Ethnicity')
plt.show()

# Box Plot
sns.boxplot(data=df, x='Citizen', y='Income')
plt.title('Box Plot for Income by Citizen')
plt.show()

# Violin Plot
sns.violinplot(data=df, x='Ethnicity', y='Income')
plt.title('Violin Plot for Income by Ethnicity')
plt.show()

# Ridgeline Plot
joyplot(df, by='Industry', column='Income', kind='kde', fill=True, linecolor="black")
plt.title('Ridgeline Plot for Income by Industry')
plt.show()

# Scatter Plot with Fit Line
sns.lmplot(data=df, x='Age', y='Income', height=6, line_kws={'color': 'red'})
plt.title('Scatter Plot with Fit Line')
plt.show()
