# Task 1 - Data Exploration
# Dataset: https://www.kaggle.com/spscientist/students-performance-in-exams
# Dataset file name used: task1_student.csv

import pandas as pd
import numpy as np

a = pd.read_csv("/content/task1_student.csv")
print(a)

print(a.shape)
a.info()
a.describe()
print(a.head())
pd.isna(a).sum()
a.dropna()
a.duplicated()
a.drop_duplicates()
