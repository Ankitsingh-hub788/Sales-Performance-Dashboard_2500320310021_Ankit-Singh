import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("Dataset/superstore_cleaned.csv")

# Existing Analytics folder
os.makedirs("Analytics", exist_ok=True)

# Date conversion
df["order_date"] = pd.to_datetime(df["order_date"])

sns.set_theme(style="whitegrid")

# CHART 4: Scatter Plot
plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=df.sample(min(3000, len(df)), random_state=42),
    x="sales",
    y="profit",
    hue="category",
    alpha=0.7
)
plt.title("Sales vs Profit Analysis")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("Analytics/scatter_sales_profit.png")
plt.close()

# CHART 5: Heatmap
plt.figure(figsize=(9, 6))
numeric_data = df[["sales", "profit", "quantity", "discount"]]
sns.heatmap(
    numeric_data.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)
plt.title("Sales Data Correlation Heatmap")
plt.tight_layout()
plt.savefig("Analytics/correlation_heatmap.png")
plt.close()

# CHART 6: Countplot
plt.figure(figsize=(9, 6))
sns.countplot(
    data=df,
    x="ship_mode",
    order=df["ship_mode"].value_counts().index
)
plt.title("Order Count by Shipping Mode")
plt.xlabel("Shipping Mode")
plt.ylabel("Number of Orders")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("Analytics/shipmode_countplot.png")
plt.close()

# CHART 7: Barplot
plt.figure(figsize=(12, 7))
sns.barplot(
    data=df,
    x="sales",
    y="sub_category",
    estimator="sum",
    errorbar=None
)
plt.title("Total Sales by Sub-Category")
plt.xlabel("Total Sales")
plt.ylabel("Sub-Category")
plt.tight_layout()
plt.savefig("Analytics/subcategory_barplot.png")
plt.close()

# CHART 8: Lineplot
monthly_profit = (
    df.set_index("order_date")
    .resample("ME")["profit"]
    .sum()
)

plt.figure(figsize=(11, 6))
sns.lineplot(
    x=monthly_profit.index,
    y=monthly_profit.values,
    marker="o"
)
plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Analytics/monthly_profit_lineplot.png")
plt.close()

print("\nSUCCESS: All 5 new charts generated!")

print("\nAnalytics folder contents:")
for file in os.listdir("Analytics"):
    if file.endswith(".png"):
        print(file)
