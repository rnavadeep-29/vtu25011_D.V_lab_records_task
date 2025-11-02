# Performance of Different Company Departments Over Year
# Dataset: Created in-code

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create synthetic dataset
data = {
    'Year': [2019, 2020, 2021, 2022, 2023]*4,
    'Department': ['Sales']*5 + ['HR']*5 + ['IT']*5 + ['Marketing']*5,
    'Revenue (Million USD)': [50, 60, 70, 85, 95, 20, 25, 28, 32, 38, 40, 45, 52, 60, 75, 35, 40, 45, 50, 55],
    'Profit (Million USD)': [10, 12, 15, 20, 22, 3, 4, 5, 6, 7, 8, 10, 12, 14, 18, 5, 6, 8, 9, 10]
}

df = pd.DataFrame(data)

# Line Plot - Revenue trend
plt.figure(figsize=(10,6))
sns.lineplot(x='Year', y='Revenue (Million USD)', hue='Department', data=df, marker='o')
plt.title('Department-wise Revenue Growth Over Years')
plt.ylabel('Revenue (Million USD)')
plt.show()

# Line Plot - Profit trend
plt.figure(figsize=(10,6))
sns.lineplot(x='Year', y='Profit (Million USD)', hue='Department', data=df, marker='o')
plt.title('Department-wise Profit Growth Over Years')
plt.ylabel('Profit (Million USD)')
plt.show()

# Bar Plot for last year comparison
latest_year = df[df['Year'] == 2023]
plt.figure(figsize=(8,6))
sns.barplot(x='Department', y='Revenue (Million USD)', data=latest_year, palette='coolwarm')
plt.title('Department Revenue Comparison (2023)')
plt.show()
