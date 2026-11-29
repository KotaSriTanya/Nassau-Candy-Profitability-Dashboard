
import pandas as pd

df = pd.read_csv(r"C:\Users\SRITA\Downloads\Nassau Candy Distributor.csv")

print("FIRST 5 ROWS:")
print(df.head())

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nDATASET INFORMATION:")
df.info()

print("\nMISSING VALUES:")
print(df.isnull().sum())

# Calculate Gross Margin %
df["Gross Margin %"] = (
    df["Gross Profit"] / df["Sales"].replace(0, pd.NA)
) * 100

# Product-wise profitability
product_analysis = df.groupby(
    ["Product ID", "Product Name"]
).agg({
    "Sales": "sum",
    "Gross Profit": "sum",
    "Cost": "sum",
    "Units": "sum"
}).reset_index()

product_analysis["Gross Margin %"] = (
    product_analysis["Gross Profit"] /
    product_analysis["Sales"].replace(0, pd.NA)
) * 100

# Sort by highest profit
product_analysis = product_analysis.sort_values(
    "Gross Profit", ascending=False
)

print("\nTOP 10 PROFITABLE PRODUCTS:")
print(product_analysis.head(10))

# Division-wise analysis
division_analysis = df.groupby("Division").agg({
    "Sales": "sum",
    "Gross Profit": "sum",
    "Cost": "sum"
}).reset_index()

division_analysis["Gross Margin %"] = (
    division_analysis["Gross Profit"] /
    division_analysis["Sales"].replace(0, pd.NA)
) * 100

print("\nDIVISION-WISE PROFITABILITY:")
print(division_analysis)

# Save results
product_analysis.to_csv("product_profitability.csv", index=False)
division_analysis.to_csv("division_profitability.csv", index=False)

print("\nAnalysis completed successfully!")

# High sales but low margin products
high_sales_threshold = product_analysis["Sales"].quantile(0.75)
low_margin_threshold = 40

risk_products = product_analysis[
    (product_analysis["Sales"] >= high_sales_threshold) &
    (product_analysis["Gross Margin %"] < low_margin_threshold)
]

print("\nHIGH SALES BUT LOW MARGIN PRODUCTS:")
print(risk_products)

# Lowest margin products
low_margin_products = product_analysis.sort_values(
    "Gross Margin %"
).head(10)

print("\n10 LOWEST MARGIN PRODUCTS:")
print(low_margin_products)

# Save results
risk_products.to_csv("margin_risk_products.csv", index=False)
low_margin_products.to_csv("low_margin_products.csv", index=False)


