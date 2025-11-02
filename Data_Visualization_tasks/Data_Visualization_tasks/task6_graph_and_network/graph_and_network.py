# Task 6 - Graph and Network Visualization
# Dataset: https://www.kaggle.com/datasets/stackoverflow/stack-overflow-tag-network
# Dataset file name used: stack_network_nodes.csv & stack_network_links.csv

import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd

G = nx.Graph(day="Stackoverflow")
df_nodes = pd.read_csv('/content/stack_network_nodes.csv')
df_links = pd.read_csv('/content/stack_network_links.csv')

for _, row in df_nodes.iterrows():
    G.add_node(row['name'], group=row['group'], nodesize=row['nodesize'])

for _, row in df_links.iterrows():
    G.add_weighted_edges_from([(row['source'], row['target'], row['value'])])

plt.figure(figsize=(15,15))
nx.draw(G, pos=nx.spring_layout(G, k=1.5, iterations=15), edge_color='#FFDEA2', width=1.5, with_labels=True, font_weight='regular')
plt.show()
