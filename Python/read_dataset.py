import pandas as pd

df = pd.read_csv("Dataset/Indian_Ecommerce_Sales.csv")

print("First 5 Rows")
print(df.head())

print("\nDataset Information")
print(df.info())

print("\nShape of Dataset")
print(df.shape)

print("\nColumn Names")
print(df.columns)

print("\nSummary Statistics")
print(df.describe())