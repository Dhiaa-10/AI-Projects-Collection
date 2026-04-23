import face_recognition as fr
import pandas as pd

import matplotlib as mb
import numpy as np
import matplotlib.pyplot as plt

# Load the dataset

df = pd.read_csv('StudentsPerformance.csv')

df.isnull().sum()



df['total_score'] = df[['math score', 'reading score', 'writing score']].sum(axis=1)

df['avrage_score'] = df['total_score']/3

print(df[['math score', 'reading score', 'writing score',  'total_score','avrage_score']].head())



average = np.mean(df['total_score'])
std_dev = np.std(df['total_score'])
max_score = np.max(df['total_score'])
min_score = np.min(df['total_score'])
print(f'متوسط المجموع: {average}')
print(f'الانحراف المعياري: {std_dev}')
print(f'أعلى مجموع: {max_score}')
print(f'أقل مجموع: {min_score}')



def classify(x):
    if x >= 240:
        return 'متميز'
    elif x < 150:
        return 'متعثر'
    else:
        return 'عادي'

df['category'] = df['total_score'].apply(classify)
df['category'].value_counts()


grouped = df.groupby('gender')['total_score'].mean()
print(grouped)



