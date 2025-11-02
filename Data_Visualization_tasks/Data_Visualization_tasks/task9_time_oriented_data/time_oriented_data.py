# Task 9 - Time Oriented Data Visualization
# Dataset: https://www.kaggle.com/datasets/muthuj7/weather-dataset
# Dataset file name used: task9_weather.csv

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression

data = pd.read_csv('/content/task9_weather.csv')
data.columns = data.columns.str.strip()
data['datetime_utc'] = pd.to_datetime(data['datetime_utc'])
data.set_index('datetime_utc', inplace=True)

# Line Graph
sns.lineplot(data=data, x=data.index, y='_tempm')
plt.title('Line Graph of Temperature over Time')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.xticks(rotation=45)
plt.show()

# Trend Line
data['_tempm'].fillna(data['_tempm'].mean(), inplace=True)
x = np.arange(len(data)).reshape(-1, 1)
y = data['_tempm'].values
model = LinearRegression()
model.fit(x, y)
trend = model.predict(x)
plt.figure(figsize=(10, 6))
plt.plot(data.index, y, color='blue', label='Temperature')
plt.plot(data.index, trend, color='red', label='Trend Line')
plt.legend()
plt.title('Temperature Trend Over Time')
plt.show()

# Area Chart
monthly_mean = data['_tempm'].resample('M').mean()
monthly_mean.plot(kind='area', color='skyblue', alpha=0.7, figsize=(10, 6))
plt.title('Monthly Mean Temperature')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.show()
