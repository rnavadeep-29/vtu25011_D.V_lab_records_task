# Task 5 - Tree and Sunburst Visualization
# Dataset: https://www.kaggle.com/datasets/doaaalsenani/usa-cers-dataset
# Dataset file name used: task5_cars.csv

import pandas as pd
import matplotlib.pyplot as plt
import squarify
import plotly.express as px

df = pd.read_csv('/content/task5_cars.csv')

# TreeMap
brand_total = df.groupby('brand')['price'].sum().reset_index()
plt.figure(figsize=(18, 12))
squarify.plot(sizes=brand_total['price'], label=brand_total['brand'], alpha=0.4)
plt.axis('off')
plt.title('Tree Map of Total Price by Brand')
plt.show()

# Sunburst
sunburst_data = df.groupby(['brand', 'model']).sum().reset_index()
fig = px.sunburst(sunburst_data, path=['brand', 'model'], values='price', title='Sunburst Display of Total Price by Brand and Model')
fig.show()
