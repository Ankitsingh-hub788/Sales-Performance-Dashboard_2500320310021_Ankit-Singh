
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project path
BASE_DIR = Path(__file__).resolve().parent.parent

# Read cleaned dataset
file_path = BASE_DIR / "Dataset" / "superstore_cleaned.csv"
df = pd.read_csv(file_path)

# Convert order date
df["order_date"] = pd.to_datetime(df["order_date"])

print("\n===== SALES PERFORMANCE ANALYSIS =====")

# 1. Total Sales
print("\nTotal Sales:", round(df["sales"].sum(), 2))

# 2. Total Profit
print("Total Profit:", round(df["profit"].sum(), 2))

# 3. Total Orders
print("Total Orders:", df["order_id"].nunique())

# 4. Total Quantity
print("Total Quantity:", df["quantity"].sum())

# 5. Category Wise Sales
category_sales = df.groupby("category")["sales"].sum()

print("\nCategory Wise Sales:")
print(category_sales)

category_sales.plot(kind="bar", title="Category Wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(BASE_DIR / "Python" / "category_sales.png")
plt.close()

# 6. Region Wise Profit
region_profit = df.groupby("region")["profit"].sum()

print("\nRegion Wise Profit:")
print(region_profit)

region_profit.plot(kind="bar", title="Region Wise Profit")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig(BASE_DIR / "Python" / "region_profit.png")
plt.close()

# 7. Monthly Sales
monthly_sales = df.groupby(
    df["order_date"].dt.to_period("M")
)["sales"].sum()

monthly_sales.index = monthly_sales.index.astype(str)

monthly_sales.plot(
    kind="line",
    marker="o",
    title="Monthly Sales Trend"
)

plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(BASE_DIR / "Python" / "monthly_sales.png")
plt.close()

print("\n===== EDA ANALYSIS COMPLETED =====")
