"""CSC350 Lab 4: Pandas hands-on
Name:Zaiba Maqbool
Roll number:24_UON_0344

Put sales.csv and sales_messy.csv in the SAME folder as this file.
Run after every task:  python lab4_pandas.py
Commit after every task (git add, git commit -m "Task N done").
"""
import numpy as np
import pandas as pd

print("pandas version:", pd.__version__)

# =====================================================================
# Task 1: Load and explore (2 marks)
# =====================================================================
print("\n=== Task 1 ===")

df = pd.read_csv("sales.csv")
print("first Five Rows data")
print(df.head())

print("shape " , df.shape)
print("Number of Columns",df.columns.tolist())

print("description")
print(df.describe().round(1))

print("Different Products")
print(df["product"].nunique())

# =====================================================================
# Task 2: Select, filter, sort (2.5 marks)
# =====================================================================
print("\n=== Task 2 ===")

print("Product and Quantity:")
print(df[["product", "qty"]].head(3))

print("city at label 3:")
print(df.loc[3, "city"])

print("Lahore Orders" , df[df["city"] == "Lahore"])

print("Electronics Orders above 1000")
print(df[(df["category"] == "Electronics") &(df["price"] > 1000)][["product", "city", "price"]])

print("3 largest qty products")
print(df.nlargest(3, "qty")[["product", "qty"]])

# =====================================================================
# Task 3: Analyse (3 marks)
# =====================================================================
print("\n=== Task 3 ===")

# 3a: Calculate revenue
df["revenue"] = df["qty"] * df["price"]
print("\nTotal Revenue:")
print(df["revenue"].sum())

# 3b: Revenue by category
print("\nRevenue by Category:")
print(df.groupby("category")["revenue"].sum())

# 3c: Revenue by city
print("\nRevenue by City:")
print(df.groupby("city")["revenue"].sum().sort_values(ascending=False))

# 3d: Top 3 products by quantity sold
print("\nTop 3 Products:")
print(
    df.groupby("product")["qty"]
    .sum()
    .sort_values(ascending=False)
    .head(3)
)

# 3e: Biggest order
print("\nBiggest Order:")
biggest_order = df["revenue"].idxmax()
print(df.loc[biggest_order, ["order_id", "product", "revenue"]])

# 3f: Big and Small orders
df["size"] = np.where(df["revenue"] >= 3000, "Big", "Small")
print("\nOrder Sizes:")
print(df["size"].value_counts())


# =====================================================================
# Task 4: Clean messy data (2.5 marks)
# =====================================================================
print("\n=== Task 4 ===")

# 4a: Load messy data
m = pd.read_csv("sales_messy.csv")
print("\nMissing Values:")
print(m.isnull().sum())

# 4b: Remove duplicate rows
m = m.drop_duplicates()

# 4c: Clean city names
m["city"] = m["city"].str.strip().str.title()

# 4d: Convert quantity into numeric
m["qty"] = pd.to_numeric(m["qty"], errors="coerce")

# 4e: Fill missing prices with median
m["price"] = m["price"].fillna(m["price"].median())

# 4f: Drop remaining missing values
m = m.dropna()
print("\nCleaned Data:")
print(m)
print("\nCleaned Data Shape:")
print(m.shape)

# 4g: Save cleaned data
m.to_csv("sales_clean.csv", index=False)
print("\nFile saved successfully as sales_clean.csv")