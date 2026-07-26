import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("Dataset/Cleaned_Indian_Ecommerce_Sales.csv")
sales_category = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8,5))
plt.bar(sales_category.index, sales_category.values)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales (₹)")

plt.show()
profit_category = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8,5))
plt.bar(profit_category.index, profit_category.values)

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit (₹)")

plt.show()
top5 = df.groupby("Customer_Name")["Sales"].sum().sort_values(ascending=False).head(5)

plt.figure(figsize=(10,5))
plt.bar(top5.index, top5.values)

plt.title("Top 5 Customers")
plt.xlabel("Customer")
plt.ylabel("Sales (₹)")

plt.xticks(rotation=20)

plt.show()
sales_category = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(6,6))
plt.pie(
    sales_category.values,
    labels=sales_category.index,
    autopct="%1.1f%%"
)

plt.title("Sales Distribution by Category")

plt.show()
