
import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("sales_data.csv")

# Data Cleaning
df.dropna(inplace=True)
df['Date'] = pd.to_datetime(df['Date'])

# Feature Engineering
df['Month'] = df['Date'].dt.month

# Monthly Revenue Analysis
monthly_revenue = df.groupby('Month')['Revenue'].sum()

plt.figure()
monthly_revenue.plot(kind='bar')
plt.title("Monthly Revenue Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.show()

# Top Selling Products
top_products = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
print("Top Selling Products:")
print(top_products.head())

# Category Wise Revenue
category_revenue = df.groupby('Category')['Revenue'].sum()
print("\nCategory Wise Revenue:")
print(category_revenue)

# Total Revenue
total_revenue = df['Revenue'].sum()
print("\nTotal Revenue:", total_revenue)
