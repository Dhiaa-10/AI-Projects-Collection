import pandas as pd
import matplotlib as mb
import numpy as np
import matplotlib.pyplot as plt

# Load the dataset

df = pd.read_csv('StudentsPerformance.csv')
df.head()

x=df['lunch'].value_counts()
print(x)
print()
print()

print(df.head())
print()
print()

print(df.info)
print()
print()

x=df.isnull().sum()
print(x)
print()
print()

# Display the shape of the dataset
print(df.describe())
print()
print()

x=df.fillna(50, inplace=True)
print(x)
print()
print()

df['total_score'] = df[['math score', 'reading score', 'writing score']]

#
x=df['average_score'] = df['total_score'] / 3
print(x)
print()
print()

x=df[['math score', 'reading score', 'writing score', 'total_score', 'average_score']].head()
print(x)
print()
print()




df['total_score'] = df[['math score', 'reading score', 'writing score']].sum(axis=1)
df['average_score'] = df['total_score'] / 3
df[['math score', 'reading score', 'writing score', 'total_score', 'average_score']].head()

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

x=df['category'] = df['total_score'].apply(classify)
print(x)
print()
print()

x=df['category'].value_counts()
print(x)
print()
print()

grouped = df.groupby('gender')['total_score'].mean()
print(grouped)



plt.hist(df['total_score'], bins=20, edgecolor='black')

# تقسيم البيانات إلى 20 فئة مع تمييز حدود الأعمدة
plt.title('Distribution of Total Scores')

# عنوان الرسم البياني
plt.xlabel('Total Score')

# تسمية المحور الأفقي (مجموع الدرجات)
plt.ylabel('Number of Students')

# تسمية المحور الرأسي (عدد الطلاب في كل فئة)
plt.show()  # عرض الرسم البياني



# حساب عدد الطلاب في كل فئة تصنيفية
categories = df['category'].value_counts()

# رسم مخطط شريطي يوضح عدد الطلاب في كل فئة
plt.bar(categories.index, categories.values)
plt.title('Number of Students in Each Category')  # عنوان الرسم البياني
plt.xlabel('Category')  # تسمية المحور الأفقي (الفئة التصنيفية)
plt.ylabel('Number of Students')  # تسمية المحور الرأسي (عدد الطلاب)
plt.show()  # عرض الرسم البياني


# رسم مخطط صندوقي لمقارنة توزيع مجموع الدرجات بين الذكور والإناث
# تصفية مجموع درجات الطلاب الذكور
male_scores = df[df['gender'] == 'male']['total_score']
# تصفية مجموع درجات الطالبات الإناث
female_scores = df[df['gender'] == 'female']['total_score']

# رسم مخطط صندوقي لمقارنة التوزيع بين الذكور والإناث
plt.boxplot([male_scores, female_scores], tick_labels=['Male', 'Female'])
plt.title('Comparison of Total Scores by Gender')  # عنوان الرسم البياني
plt.xlabel('Gender')  # تسمية المحور الأفقي (الجنس)
plt.ylabel('Total Score')  # تسمية المحور الرأسي (مجموع الدرجات)
plt.show()  # عرض الرسم البياني


plt.scatter(df['math score'], df['reading score'])
plt.title('Math Score vs Reading Score')  # عنوان الرسم البياني
plt.xlabel('Math Score')  # تسمية المحور الأفقي (درجة الرياضيات)
plt.ylabel('Reading Score')  # تسمية المحور الرأسي (درجة القراءة)
plt.show()  # عرض الرسم البياني

# # حساب عدد الطلاب في كل مستوى تعليم الوالدين
parental_education_counts = df['parental level of education'].value_counts()

# رسم المخطط الشريطي الأفقي
plt.barh(parental_education_counts.index, parental_education_counts.values)
plt.title('Number of Students by Parental Education Level')  # عنوان الرسم البياني
plt.xlabel('Number of Students')  # تسمية المحور الأفقي (عدد الطلاب)
plt.ylabel('Parental Education Level')  # تسمية المحور الرأسي (مستوى تعليم الوالدين)
plt.show()  # عرض الرسم البياني


# رسم مخطط شريطي مكدس يوضح توزيع الطلاب حسب الجنس والفئة التصنيفية
pd.crosstab(df['gender'], df['category']).plot(kind='bar', stacked=True)
plt.title('Number of Students by Gender and Category')  # عنوان الرسم البياني
plt.xlabel('Gender')  # تسمية المحور الأفقي (الجنس)
plt.ylabel('Number of Students')  # تسمية المحور الرأسي (عدد الطلاب)
plt.show()  # عرض الرسم البياني

print("أهم النتائج:\n")
print("- عدد الطلاب المتفوقين:", (df['category']=='متميز').sum())
print("- عدد الطلاب المتعثرين:", (df['category']=='متعثر').sum())
print("- أعلى متوسط حسب الجنس:\n", grouped)


mean_math = df['math score'].mean()
mean_reading = df['reading score'].mean()
mean_writing = df['writing score'].mean()
print("متوسط الرياضيات:", mean_math)
print("متوسط القراءة:", mean_reading)
print("متوسط الكتابة:", mean_writing)

# رسم هيستوجرام لتوزيع درجات القراءة
plt.hist(df['reading score'], bins=15, edgecolor='black')  # تقسيم البيانات إلى 15 فئة مع تمييز حدود الأعمدة باللون الأسود
plt.title('Reading Score Distribution')  # عنوان الرسم البياني
plt.xlabel('Reading Score')  # تسمية المحور الأفقي (درجة القراءة)
plt.ylabel('Number of Students')  # تسمية المحور الرأسي (عدد الطلاب)
plt.show()  # عرض الرسم البياني


above_avg = df[(df['test preparation course'] == 'completed') & (df['total_score'] > average)]
print("عدد الطلاب حضروا كورس التحضير وحققوا مجموع أعلى من المتوسط:", above_avg.shape[0])