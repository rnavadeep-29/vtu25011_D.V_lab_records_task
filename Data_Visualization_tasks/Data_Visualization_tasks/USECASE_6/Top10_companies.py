# Top 10 Startup Investment Analysis
# Dataset: Created in-code

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create a sample dataset
data = {
    'Startup': ['Paytm', 'Flipkart', 'Zomato', 'Swiggy', 'Ola', 'Byjus', 'Dream11', 'PhonePe', 'Meesho', 'CRED'],
    'Sector': ['Fintech', 'E-commerce', 'FoodTech', 'FoodTech', 'Transport', 'EdTech', 'Sports', 'Fintech', 'E-commerce', 'Fintech'],
    'Investment (Million USD)': [2000, 4500, 1800, 1600, 2500, 2800, 900, 1200, 1100, 1500]
}

df = pd.DataFrame(data)

# Sort and pick Top 10
top10 = df.sort_values(by='Investment (Million USD)', ascending=False).head(10)

# Bar Chart
plt.figure(figsize=(10,6))
sns.barplot(x='Investment (Million USD)', y='Startup', data=top10, palette='viridis')
plt.title('Top 10 Startups by Investment')
plt.xlabel('Investment (Million USD)')
plt.ylabel('Startup')
plt.show()

# Pie Chart - Investment by Sector
sector_investment = df.groupby('Sector')['Investment (Million USD)'].sum()
plt.figure(figsize=(6,6))
plt.pie(sector_investment, labels=sector_investment.index, autopct='%1.1f%%', startangle=90)
plt.title('Investment Distribution by Sector')
plt.show()
