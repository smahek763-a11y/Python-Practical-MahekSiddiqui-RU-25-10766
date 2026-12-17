
import pandas as pd
import numpy as np

# Step 1: Create sales dataset
data = {
    "Order_ID": range(1, 16),
    "Date": pd.date_range("2026-01-01", periods=15),
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East"
    ],
    "Category": [
        "Electronics", "Clothing", "Furniture", "Electronics",
        "Clothing", "Furniture", "Electronics", "Clothing",
        "Furniture", "Electronics", "Clothing", "Furniture",
        "Electronics", "Clothing", "Furniture"
    ],
    "Product": [
        "Laptop", "Shirt", "Chair", "Phone", "Jeans",
        "Table", "Tablet", "Jacket", "Sofa", "Laptop",
        "Shirt", "Chair", "Phone", "Jeans", "Table"
    ],
    "Units_Sold": [
        2, 5, np.nan, 3, 4, 2, 6, 3, 1, 2, 5, 4, 3, 2, 1
    ],
    "Unit_Price": [
        50000, 800, 3000, 20000, np.nan,
        7000, 15000, 2500, 30000, 50000,
        800, 3000, 20000, 1200, 7000
    ]
}

df = pd.DataFrame(data)

# Add two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("===== ORIGINAL DATASET =====")
print(df)

# Step 2: Remove duplicate rows
df = df.drop_duplicates()

# Step 3: Handle missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

print("\n===== CLEANED DATASET =====")
print(df)

# Step 4: Calculate Total Sales using Series arithmetic
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n===== TOTAL SALES =====")
print(df[["Product", "Units_Sold", "Unit_Price", "Total_Sales"]])

# Step 5: Demonstrate loc and iloc
print("\n===== LOC EXAMPLE =====")
print(df.loc[0:4, ["Product", "Total_Sales"]])

print("\n===== ILOC EXAMPLE =====")
print(df.iloc[0:5, 0:4])

# Step 6: Filter sales above 10000
print("\n===== FILTERED SALES =====")
print(df.loc[df["Total_Sales"] > 10000])

# Step 7: Group by Region and Category
print("\n===== REGION WISE SUMMARY =====")
region_summary = df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
)
print(region_summary)

print("\n===== CATEGORY WISE SUMMARY =====")
category_summary = df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
)
print(category_summary)

# Step 8: Statistical description
print("\n===== DESCRIPTIVE STATISTICS =====")
print(df.describe())

print("\nSales data cleaning and aggregation completed!")
