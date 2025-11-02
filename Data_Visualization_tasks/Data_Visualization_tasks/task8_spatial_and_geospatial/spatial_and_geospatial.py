# Task 8 - Spatial and Geospatial Visualization
# Dataset: https://www.kaggle.com/datasets/saisirishan/cities-and-towns-in-tamil-nadu-population-statistics
# Dataset file name used: task8_tn_cities.csv

import pandas as pd
import plotly.express as px

df = pd.read_csv('/content/task8_tn_cities.csv')
fig = px.scatter_geo(df, locations="City", locationmode="country names", color="District", size="Population_2011_03_01", projection="natural earth", title="Cities and Towns in Tamil Nadu - Population 2011")
fig.show()
