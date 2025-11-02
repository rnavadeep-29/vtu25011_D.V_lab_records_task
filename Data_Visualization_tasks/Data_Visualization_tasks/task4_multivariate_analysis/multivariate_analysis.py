# Task 4 - Multivariate Analysis
# Dataset: https://www.kaggle.com/datasets/samuelcortinhas/credit-card-approval-clean-data
# Dataset file name used: task4_credit.csv

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

df = pd.read_csv("/content/task4_credit.csv")

# Scatterplot Matrix
sns.pairplot(df[['Age', 'Debt', 'YearsEmployed']])
plt.show()

# Parallel Coordinates
attributes = ["Age", "Debt", "CreditScore"]
fig = px.parallel_coordinates(df, color="Approved", dimensions=attributes, color_continuous_scale=px.colors.diverging.Tealrose)
fig.show()

# Line Graph
first_20 = df.head(20)
plt.plot(first_20['Age'], first_20['Debt'], label='Debt')
plt.plot(first_20['Age'], first_20['CreditScore'], label='Credit Score')
plt.legend()
plt.title('Line Graph: Age vs Debt and Credit Score')
plt.show()

# Stacked Bar Chart
grouped = first_20.groupby('Age').sum()[['Debt', 'CreditScore']]
grouped.plot(kind='bar', stacked=True)
plt.title('Stacked Bar Chart: Debt and Credit Score by Age')
plt.show()
