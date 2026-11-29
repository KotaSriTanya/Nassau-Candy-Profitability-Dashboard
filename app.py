
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Nassau Candy Profitability Dashboard",
    layout="wide"
)

st.title("🍫 Nassau Candy Profitability Dashboard")
st.write("Product Line Profitability & Margin Performance Analysis")

# 1. Load dataset
df = pd.read_csv(
    r"C:\Users\SRITA\Downloads\Nassau Candy Distributor.csv"
)

# 2. Sidebar filters
st.sidebar.header("Dashboard Filters")

selected_divisions = st.sidebar.multiselect(
    "Choose Division",
    sorted(df["Division"].unique()),
    default=sorted(df["Division"].unique())
)

selected_regions = st.sidebar.multiselect(
    "Choose Region",
    sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

# 3. Apply filters
df = df[
    df["Division"].isin(selected_divisions) &
    df["Region"].isin(selected_regions)
]

if df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

# 4. Product analysis
products = df.groupby(
    ["Product ID", "Product Name"]
).agg({
    "Sales": "sum",
    "Gross Profit": "sum",
    "Cost": "sum",
    "Units": "sum"
}).reset_index()

products["Gross Margin %"] = (
    products["Gross Profit"] /
    products["Sales"].replace(0, pd.NA)
) * 100

# 5. Division analysis
divisions = df.groupby("Division").agg({
    "Sales": "sum",
    "Gross Profit": "sum",
    "Cost": "sum"
}).reset_index()

divisions["Gross Margin %"] = (
    divisions["Gross Profit"] /
    divisions["Sales"].replace(0, pd.NA)
) * 100

# 6. KPI calculations
total_sales = df["Sales"].sum()
total_profit = df["Gross Profit"].sum()
total_cost = df["Cost"].sum()

overall_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)

# 7. KPI display
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Gross Profit", f"${total_profit:,.2f}")
col3.metric("Total Cost", f"${total_cost:,.2f}")
col4.metric("Gross Margin", f"{overall_margin:.2f}%")

st.divider()

# 8. Top 10 profitable products
st.subheader("Top 10 Products by Gross Profit")

top_products = products.nlargest(10, "Gross Profit")

st.bar_chart(
    top_products.set_index("Product Name")["Gross Profit"]
)


# Product Margin Comparison
st.subheader("Top 10 Products by Gross Margin")

top_margin = products.nlargest(10, "Gross Margin %")

st.bar_chart(
    top_margin.set_index("Product Name")["Gross Margin %"]
)
# 9. Division performance
st.subheader("Division-wise Gross Profit")

st.bar_chart(
    divisions.set_index("Division")["Gross Profit"]
)

st.subheader("Division-wise Gross Margin")

st.bar_chart(
    divisions.set_index("Division")["Gross Margin %"]
)

# 10. Sales vs Profit

# Sales vs Gross Profit Analysis
st.subheader("Sales vs Gross Profit Analysis")

st.scatter_chart(
    products,
    x="Sales",
    y="Gross Profit"
)

# 11. Margin risk products
st.subheader("High Sales but Low Margin Products")

high_sales_threshold = products["Sales"].quantile(0.75)

margin_risk = products[
    (products["Gross Margin %"] < 40) &
    (products["Sales"] >= high_sales_threshold)
]

st.dataframe(margin_risk, use_container_width=True)

# 12. Lowest margin products
st.subheader("Lowest 10 Gross Margin Products")

st.dataframe(
    products.nsmallest(10, "Gross Margin %"),
    use_container_width=True
)

# 13. Download reports
st.divider()
st.subheader("Download Analysis Reports")

st.download_button(
    "Download Product Profitability CSV",
    products.to_csv(index=False),
    "product_profitability.csv",
    "text/csv"
)

st.download_button(
    "Download Division Profitability CSV",
    divisions.to_csv(index=False),
    "division_profitability.csv",
    "text/csv"
)

st.success("Dashboard loaded successfully!")
