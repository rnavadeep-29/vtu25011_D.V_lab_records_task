# Task 2 - Univariate Analysis
# Dataset: https://www.kaggle.com/datasets/rhuebner/human-resources-data-set
# Dataset file name used: task2_employee.csv

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("/content/task2_employee.csv")

# Pie Chart (Categorical Data)
categorical_column = 'Gender'
category_counts = df[categorical_column].value_counts()
plt.pie(category_counts, labels=category_counts.index, autopct='%1.1f%%', startangle=90, colors=['skyblue', 'lightcoral'])
plt.title(f'Pie Chart of {categorical_column}')
plt.axis('equal')
plt.show()

# Bar Chart (Categorical Data)
categorical_column = 'City'
category_counts = df[categorical_column].value_counts()
plt.bar(category_counts.index, category_counts, color=['skyblue', 'lightcoral', 'lightgreen', 'orange'])
plt.title(f'Bar Chart of {categorical_column}')
plt.xlabel(categorical_column)
plt.ylabel('Count')
plt.show()

# Histogram (Continuous Data)
continuous_column = 'Age'
plt.hist(df[continuous_column], bins=10, edgecolor='black')
plt.title(f'{continuous_column} Distribution')
plt.xlabel(continuous_column)
plt.ylabel('Frequency')
plt.show()

# Density Plot
sns.kdeplot(df[continuous_column], fill=True)
plt.title(f'Density Plot of {continuous_column}')
plt.xlabel(continuous_column)
plt.ylabel('Density')
plt.show()

# Rug Plot
sns.rugplot(df['JoiningYear'], height=0.5)
plt.title('Rug Plot of JoiningYear')
plt.xlabel('JoiningYear')
plt.yticks([])
plt.show()
