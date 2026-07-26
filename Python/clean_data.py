import pandas as pd

# Read the dataset
df = pd.read_csv("Dataset/Indian_Ecommerce_Sales.csv")

# Display first 5 rows
print("First 5 Rows")
print(df.head())

# Check dataset shape
print("\nRows and Columns:")
print(df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Save cleaned dataset
df.to_csv("Dataset/Cleaned_Indian_Ecommerce_Sales.csv", index=False)

print("\n✅ Data cleaned successfully!")