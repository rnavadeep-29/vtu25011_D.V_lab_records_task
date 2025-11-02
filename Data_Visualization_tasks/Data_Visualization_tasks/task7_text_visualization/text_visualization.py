# Task 7 - Text Network Visualization
# Dataset file name used: task7_text.csv (optional)

from wordcloud import WordCloud
import matplotlib.pyplot as plt

details = "Data visualization is the visual and interactive exploration and representation of data of any type. This covers concepts, practices, and tools for analyzing and presenting business data."

wordcloud = WordCloud(width=800, height=800, background_color='white', stopwords=[], min_font_size=10).generate(details)
plt.figure(figsize=(5,5))
plt.imshow(wordcloud)
plt.axis("off")
plt.tight_layout(pad=0)
plt.show()
