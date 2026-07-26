from faker import Faker
import pandas as pd
import random

fake = Faker("en_IN")

data = []

for i in range(1, 21):  # Creates 20 sample rows
    data.append({
        "Order_ID": f"ORD{i:04}",
        "Order_Date": fake.date_between(start_date="-1y", end_date="today"),
        "Customer_ID": f"C{i:03}",
        "Customer_Name": fake.name(),
        "City": fake.city(),
        "State": fake.state(),
        "Category": random.choice(["Electronics", "Furniture", "Office Supplies"]),
        "Product": random.choice(["Laptop", "Chair", "Notebook", "Mobile", "Printer"]),
        "Quantity": random.randint(1, 5),
        "Sales": random.randint(500, 60000),
        "Discount": random.choice([0, 5, 10, 15]),
        "Profit": random.randint(100, 8000)
    })

df = pd.DataFrame(data)

df.to_csv("Dataset/Indian_Ecommerce_Sales.csv", index=False)

print("Dataset created successfully!")