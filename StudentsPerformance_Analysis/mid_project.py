import pandas as pd
import matplotlib.pyplot as plt

# تحليل بيانات Superstore باستخدام Pandas
df = pd.read_csv("Sample - Superstore.csv", encoding='ISO-8859-1')


#معلومات الملف
print(df.info())


print("\nعدد القيم الفارغة في كل عمود :")
print(df.isnull().sum())


# تحويل القيم الخاطئة إلى NaN
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
df['Ship Date'] = pd.to_datetime(df['Ship Date'], errors='coerce')
df['Postal Code'] = pd.to_numeric(df['Postal Code'], errors='coerce')
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
df['Discount'] = pd.to_numeric(df['Discount'], errors='coerce')


# حذف القيم الفارغة والتكرارات
df.dropna( inplace=True)
df.drop_duplicates(inplace=True)

# عرض البيانات بعد التنظيف
print()
print()
print(df.info())
print()
print()




# حساب إجمالي المبيعات والأرباح لكل فئة
grouped_cat = df.groupby('Category')['Sales'].sum()
print(grouped_cat)
print()
print()


# حساب متوسط الأرباح لكل منطقة
grouped_reg = df.groupby('Region')['Profit'].mean()
print(grouped_reg)
print()
print()


# تصنيف العملاء بناءً على إجمالي المبيعات
grouped_C_Name = df.groupby('Customer Name')['Sales'].sum()

# تعريف دالة لتصنيف العملاء بناءً على إجمالي المبيعات
def cust_cat(x):
    if x >= 7000:
        return 'VIP Customer'
    elif x < 2500:
        return 'Rare Customer'
    else:
        return "Normal Customer"

# طباعة تصنيف الزبائن
Customer_Category = grouped_C_Name.apply(cust_cat)
print(Customer_Category.value_counts())
print()
print()




# إحصائيات وصفية للربح والكمية
print(df[['Quantity', 'Profit']].describe())
print()
print()

# حساب معامل الارتباط بين Quantity و Profit
correlation = df['Quantity'].corr(df['Profit'])

# طباعة معامل الارتباط
print(round(correlation, 4))# النتيجة 0.0663 تشير إلى وجود علاقة ضعيفة جدًا بين الكمية والربح
print()
print()




# أداء كل فرع في المبيعات والأرباح
grouped_Segment = df.groupby('Segment')[['Sales','Profit']].sum()
print(grouped_Segment)
print()
print()


# رسم بياني لإجمالي المبيعات لكل فئة
plt.bar(grouped_cat.index, grouped_cat.values)
plt.xlabel('Category')
plt.ylabel('The Sum of Sales')
plt.title('The Sum of Sales for Categories')
plt.show()


# رسم بياني لمتوسط الأرباح لكل منطقة
plt.pie(grouped_reg.values, labels=grouped_reg.index,autopct='%1.1f%%')
plt.title('Average Profit by Region')
plt.show()


# رسم بياني لوصف ترابط كمية الشراء والمبيعات
plt.scatter(df['Quantity'], df['Profit'])
plt.xlabel('Quantity')
plt.ylabel('Profit')
plt.title('Correlation between Quantity and Profit')
plt.show()



# رسم بياني لإجمالي المبيعات لكل سنة
df = df.sort_values(by='Order Date')
df.set_index('Order Date').resample('YE')['Sales'].sum().plot()
plt.xlabel('Order Date')
plt.ylabel('Sales')
plt.title('Sales Over Time')
plt.show()




# رسم بياني يوضح عدد الزبائن في كل تصنيف
cat_of_C =Customer_Category.value_counts()
plt.bar(cat_of_C.index, cat_of_C.values)
plt.xlabel('Category of Customer')
plt.ylabel('Number of Customers')
plt.title('Number of Customers in Each Category')
plt.show()



# مخطط بياني لأداء الفروع من حيث الربح
plt.pie(grouped_Segment['Profit'].values, labels=grouped_Segment['Profit'].index,autopct='%1.1f%%')
plt.title('Average Profit by Segment')
plt.show()

