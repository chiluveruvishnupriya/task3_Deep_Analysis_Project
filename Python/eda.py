import pandas as pd

# Read the cleaned dataset
df = pd.read_csv("Dataset/Cleaned_Indian_Ecommerce_Sales.csv")

# Total Sales
print("Total Sales: ₹", df["Sales"].sum())

# Total Profit
print("Total Profit: ₹", df["Profit"].sum())

# Average Sales
print("Average Sales: ₹", df["Sales"].mean())

# Total Orders
print("Total Orders:", len(df))
print("\nSales by Category")
print(df.groupby("Category")["Sales"].sum())
print("\nProfit by Category")
print(df.groupby("Category")["Profit"].sum())
print("\nSales by City")
print(df.groupby("City")["Sales"].sum())
print("\nTop 5 Customers")

top_customers = df.groupby("Customer_Name")["Sales"].sum().sort_values(ascending=False)

print(top_customers.head())