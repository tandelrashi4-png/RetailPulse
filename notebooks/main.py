import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("data/sales.csv")

# Display Dataset
print("RetailPulse Dataset")
print(df.head())

# Dataset Information
print("\nDataset Information")
print(df.info())

# Missing Values
print("\nMissing Values")
print(df.isnull().sum())

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# Total Revenue
print("\nTotal Revenue:", df["Revenue"].sum())

# Product Wise Revenue
print("\nProduct Wise Revenue")
print(df.groupby("Product")["Revenue"].sum())

# Category Wise Revenue
print("\nCategory Wise Revenue")
print(df.groupby("Category")["Revenue"].sum())

# Top Selling Products
print("\nTop Selling Product")
print(df.groupby("Product")["Quantity"].sum().sort_values(ascending=False))


# =========================
# DATA VISUALIZATION
# =========================

# 1. Category Wise Revenue Chart
category_revenue = df.groupby("Category")["Revenue"].sum()

plt.figure(figsize=(7,5))
category_revenue.plot(kind="bar")
plt.title("Category Wise Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=0)

plt.savefig("category_revenue.png")
plt.close()


# 2. Product Wise Revenue Chart
product_revenue = df.groupby("Product")["Revenue"].sum()

plt.figure(figsize=(8,5))
product_revenue.plot(kind="bar")
plt.title("Product Wise Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45)

plt.savefig("product_revenue.png")
plt.close()


# 3. Top Selling Product Chart
top_product = df.groupby("Product")["Quantity"].sum()

plt.figure(figsize=(8,5))
top_product.plot(kind="bar")
plt.title("Top Selling Products")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=45)

plt.savefig("top_products.png")
plt.close()


print("\nCharts Created Successfully!")
