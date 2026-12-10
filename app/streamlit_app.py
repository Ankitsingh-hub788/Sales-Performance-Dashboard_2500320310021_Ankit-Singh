
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Sales Performance Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. LOAD DATASET
# ==========================================

@st.cache_data
def load_data():
    df = pd.read_csv("Dataset/superstore_cleaned.csv")

    df["order_date"] = pd.to_datetime(df["order_date"])
    df["ship_date"] = pd.to_datetime(df["ship_date"])

    return df


df = load_data()

# ==========================================
# 3. DASHBOARD TITLE
# ==========================================

st.title("📊 Sales Performance Dashboard")

st.markdown(
    "### Analyze sales, profit, customers and business performance"
)

st.divider()

# ==========================================
# 4. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🎛️ Dashboard Filters")

st.sidebar.subheader("Date Range")

min_date = df["order_date"].min().date()
max_date = df["order_date"].max().date()

date_range = st.sidebar.date_input(
    "Select Order Date",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

st.sidebar.subheader("?? Region Filter")

all_regions = sorted(df["region"].dropna().unique().tolist())

regions = ["All Regions"] + all_regions

selected_regions = st.sidebar.multiselect(
    "Select Regions",
    options=regions,
    default=["All Regions"]
)

if "All Regions" in selected_regions:
    selected_regions = all_regions


st.sidebar.subheader("Category")

categories = sorted(df["category"].dropna().unique())

selected_categories = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=categories
)

st.sidebar.subheader("Customer Segment")

segments = sorted(df["segment"].dropna().unique())

selected_segments = st.sidebar.multiselect(
    "Select Segment",
    segments,
    default=segments
)

# ==========================================
# 5. FILTER DATA
# ==========================================

if len(date_range) == 2:

    start_date, end_date = date_range

    filtered_df = df[
        (df["order_date"].dt.date >= start_date) &
        (df["order_date"].dt.date <= end_date) &
        (df["region"].isin(selected_regions)) &
        (df["category"].isin(selected_categories)) &
        (df["segment"].isin(selected_segments))
    ].copy()

else:
    filtered_df = df.iloc[0:0].copy()


# ==========================================
# 6. CHECK FILTERED DATA
# ==========================================

if filtered_df.empty:

    st.warning(
        "No data available. Please change your filters."
    )

    st.stop()


# ==========================================
# 7. CALCULATE KPIs
# ==========================================

total_sales = filtered_df["sales"].sum()

total_profit = filtered_df["profit"].sum()

total_orders = filtered_df["order_id"].nunique()

total_quantity = filtered_df["quantity"].sum()

average_order_value = (
    total_sales / total_orders
    if total_orders > 0 else 0
)

profit_margin = (
    (total_profit / total_sales) * 100
    if total_sales != 0 else 0
)


# ==========================================
# 8. DISPLAY SIX KPI CARDS
# ==========================================

st.subheader("📈 Business Performance Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Sales",
    f"${total_sales:,.2f}"
)

col2.metric(
    "Total Profit",
    f"${total_profit:,.2f}"
)

col3.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Average Order Value",
    f"${average_order_value:,.2f}"
)

col5.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)

col6.metric(
    "Quantity Sold",
    f"{total_quantity:,}"
)

st.divider()


# ==========================================
# 9. CHART 1 - CATEGORY-WISE SALES
# ==========================================

st.subheader("1. Category-wise Sales")

category_sales = (
    filtered_df.groupby("category", as_index=False)["sales"]
    .sum()
    .sort_values("sales", ascending=False)
)

fig1 = px.bar(
    category_sales,
    x="category",
    y="sales",
    color="category",
    title="Sales by Product Category",
    labels={
        "category": "Category",
        "sales": "Total Sales"
    },
    text_auto=".2s"
)

fig1.update_layout(showlegend=False)

st.plotly_chart(fig1, width="stretch")


# ==========================================
# 10. CHART 2 - REGION-WISE PROFIT
# ==========================================

st.subheader("2. Region-wise Profit")

region_profit = (
    filtered_df.groupby("region", as_index=False)["profit"]
    .sum()
    .sort_values("profit", ascending=False)
)

fig2 = px.bar(
    region_profit,
    x="region",
    y="profit",
    color="region",
    title="Profit by Region",
    labels={
        "region": "Region",
        "profit": "Total Profit"
    },
    text_auto=".2s"
)

fig2.update_layout(showlegend=False)

st.plotly_chart(fig2, width="stretch")


# ==========================================
# ==========================================
# REGIONAL SALES AND PROFIT COMPARISON
# ==========================================

st.subheader("?? Regional Sales Comparison")

region_comparison = (
    filtered_df.groupby("region", as_index=False)
    .agg(
        sales=("sales", "sum"),
        profit=("profit", "sum")
    )
)

fig_region = px.bar(
    region_comparison,
    x="region",
    y=["sales", "profit"],
    barmode="group",
    title="Sales vs Profit by Region",
    labels={
        "region": "Region",
        "value": "Amount ($)",
        "variable": "Metric"
    },
    color_discrete_sequence=["#2563EB", "#16A34A"]
)

st.plotly_chart(fig_region, width="stretch")

# ==========================================

# 11. CHART 3 - MONTHLY SALES TREND
# ==========================================

st.subheader("3. Monthly Sales Trend")

monthly_sales = (
    filtered_df
    .groupby(pd.Grouper(key="order_date", freq="MS"))["sales"]
    .sum()
    .reset_index()
)

fig3 = px.line(
    monthly_sales,
    x="order_date",
    y="sales",
    markers=True,
    title="Monthly Sales Performance",
    labels={
        "order_date": "Month",
        "sales": "Total Sales"
    }
)

st.plotly_chart(fig3, width="stretch")


# ==========================================
# 12. CHART 4 - SALES VS PROFIT
# ==========================================

st.subheader("4. Sales vs Profit Analysis")

fig4 = px.scatter(
    filtered_df,
    x="sales",
    y="profit",
    color="category",
    size="quantity",
    hover_data=["product_name", "region"],
    title="Relationship Between Sales and Profit",
    labels={
        "sales": "Sales",
        "profit": "Profit"
    }
)

st.plotly_chart(fig4, width="stretch")


# ==========================================
# 13. CHART 5 - CORRELATION HEATMAP
# ==========================================

st.subheader("5. Correlation Heatmap")

numeric_columns = [
    "sales",
    "profit",
    "quantity",
    "discount"
]

correlation = filtered_df[numeric_columns].corr()

fig5 = px.imshow(
    correlation,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    title="Correlation Between Numerical Variables"
)

st.plotly_chart(fig5, width="stretch")


# ==========================================
# 14. CHART 6 - SHIPPING MODE
# ==========================================

st.subheader("6. Shipping Mode Distribution")

shipping_data = (
    filtered_df.groupby("ship_mode")["order_id"]
    .nunique()
    .reset_index(name="orders")
    .sort_values("orders", ascending=False)
)

fig6 = px.bar(
    shipping_data,
    x="ship_mode",
    y="orders",
    color="ship_mode",
    title="Orders by Shipping Mode",
    labels={
        "ship_mode": "Shipping Mode",
        "orders": "Number of Orders"
    },
    text_auto=True
)

fig6.update_layout(showlegend=False)

st.plotly_chart(fig6, width="stretch")


# ==========================================
# 15. CHART 7 - SUBCATEGORY SALES
# ==========================================

st.subheader("7. Subcategory-wise Sales")

subcategory_sales = (
    filtered_df.groupby("sub_category", as_index=False)["sales"]
    .sum()
    .sort_values("sales", ascending=True)
)

fig7 = px.bar(
    subcategory_sales,
    x="sales",
    y="sub_category",
    orientation="h",
    color="sales",
    title="Sales by Product Subcategory",
    labels={
        "sales": "Total Sales",
        "sub_category": "Subcategory"
    }
)

st.plotly_chart(fig7, width="stretch")


# ==========================================
# 16. CHART 8 - MONTHLY PROFIT TREND
# ==========================================

st.subheader("8. Monthly Profit Trend")

monthly_profit = (
    filtered_df
    .groupby(pd.Grouper(key="order_date", freq="MS"))["profit"]
    .sum()
    .reset_index()
)

fig8 = px.line(
    monthly_profit,
    x="order_date",
    y="profit",
    markers=True,
    title="Monthly Profit Performance",
    labels={
        "order_date": "Month",
        "profit": "Total Profit"
    }
)

st.plotly_chart(fig8, width="stretch")


# ==========================================
# 17. DATA TABLE
# ==========================================

st.divider()

st.subheader("📋 Sales Transaction Details")

st.caption(
    f"Showing {len(filtered_df):,} filtered records"
)

st.dataframe(
    filtered_df,
    width="stretch",
    hide_index=True
)


# ==========================================
# 18. DOWNLOAD FILTERED DATA
# ==========================================

st.subheader("📥 Download Report")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Sales Data",
    data=csv_data,
    file_name="sales_dashboard_report.csv",
    mime="text/csv"
)


# ==========================================
# 19. FOOTER
# ==========================================

st.divider()

st.markdown(
    "**Sales Performance Dashboard** | "
    "Built using Python, Pandas, Plotly and Streamlit"
)

st.caption("Data Source: Superstore Cleaned Dataset")

# ==========================================
# 20. SQL BUSINESS INSIGHTS
# ==========================================

st.divider()
st.header("SQL Business Insights")
st.caption("Business analysis generated from the SQL database")

import os

results_path = os.path.join("SQL", "Results")

if os.path.exists(results_path):

    overall = pd.read_csv(os.path.join(results_path, "01_overall_sales.csv"))
    category_sql = pd.read_csv(os.path.join(results_path, "02_category_sales.csv"))
    region_sql = pd.read_csv(os.path.join(results_path, "03_region_performance.csv"))
    products_sql = pd.read_csv(os.path.join(results_path, "04_top_10_products.csv"))
    customers_sql = pd.read_csv(os.path.join(results_path, "05_top_10_customers.csv"))
    monthly_sql = pd.read_csv(os.path.join(results_path, "06_monthly_sales_trend.csv"))
    loss_sql = pd.read_csv(os.path.join(results_path, "07_loss_making_products.csv"))
    segment_sql = pd.read_csv(os.path.join(results_path, "08_segment_performance.csv"))

    st.subheader("Overall SQL Performance")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Sales", f"${overall['total_sales'][0]:,.2f}")
    c2.metric("Total Profit", f"${overall['total_profit'][0]:,.2f}")
    c3.metric("Total Orders", f"{overall['total_orders'][0]:,}")
    c4.metric("Total Quantity", f"{overall['total_quantity'][0]:,}")

    st.subheader("Category-wise SQL Analysis")
    st.dataframe(category_sql, width="stretch")

    st.subheader("Region-wise SQL Performance")
    st.dataframe(region_sql, width="stretch")

    st.subheader("Monthly SQL Sales Trend")
    st.line_chart(monthly_sql.set_index("month_name")["monthly_sales"])

    st.subheader("Top 10 Products")
    st.dataframe(products_sql, width="stretch")

    st.subheader("Top 10 Customers")
    st.dataframe(customers_sql, width="stretch")

    st.subheader("Loss-making Products")
    st.dataframe(loss_sql, width="stretch")

    st.subheader("Segment-wise Performance")
    st.dataframe(segment_sql, width="stretch")

else:
    st.warning("SQL Results folder not found. Please run the SQL export script.")




