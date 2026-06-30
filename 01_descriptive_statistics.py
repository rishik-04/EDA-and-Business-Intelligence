"""
01_descriptive_statistics.py
-----------------------------
STEP 1 – Descriptive Statistics & Univariate Analysis
Calculates and prints key summary statistics for all numerical and
categorical fields across the three datasets.

Run AFTER: python data/generate_data.py
"""

import pandas as pd
import numpy as np
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

# ── Load Data ─────────────────────────────────────────────────────────────────
orders    = pd.read_csv(os.path.join(DATA_DIR, "orders.csv"),    parse_dates=["order_date"])
customers = pd.read_csv(os.path.join(DATA_DIR, "customers.csv"), parse_dates=["acquisition_date"])
products  = pd.read_csv(os.path.join(DATA_DIR, "products.csv"))

# ═════════════════════════════════════════════════════════════════════════════
# 1. ORDERS – NUMERICAL SUMMARY
# ═════════════════════════════════════════════════════════════════════════════
print("=" * 60)
print("ORDERS — NUMERICAL SUMMARY")
print("=" * 60)

num_cols_orders = ["quantity", "unit_price", "total_amount", "marketing_spend"]
desc = orders[num_cols_orders].describe().round(2)
print(desc.to_string())

print("\n── Additional Stats ──")
for col in num_cols_orders:
    series = orders[col]
    print(f"\n  {col}:")
    print(f"    Skewness  : {series.skew():.3f}")
    print(f"    Kurtosis  : {series.kurt():.3f}")
    print(f"    Median    : {series.median():.2f}")
    print(f"    IQR       : {(series.quantile(0.75) - series.quantile(0.25)):.2f}")

# ═════════════════════════════════════════════════════════════════════════════
# 2. ORDERS – CATEGORICAL SUMMARY
# ═════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("ORDERS — CATEGORICAL SUMMARY")
print("=" * 60)

cat_cols_orders = ["region", "order_status"]
for col in cat_cols_orders:
    vc = orders[col].value_counts()
    pct = (vc / len(orders) * 100).round(1)
    summary = pd.DataFrame({"Count": vc, "Percentage (%)": pct})
    print(f"\n  {col.upper()}\n{summary.to_string()}")

# ═════════════════════════════════════════════════════════════════════════════
# 3. CUSTOMERS – NUMERICAL & CATEGORICAL SUMMARY
# ═════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("CUSTOMERS — NUMERICAL SUMMARY")
print("=" * 60)
print(customers[["age", "loyalty_score"]].describe().round(2).to_string())

print("\n" + "=" * 60)
print("CUSTOMERS — CATEGORICAL SUMMARY")
print("=" * 60)
for col in ["gender", "city", "marketing_channel"]:
    vc  = customers[col].value_counts()
    pct = (vc / len(customers) * 100).round(1)
    print(f"\n  {col.upper()}")
    print(pd.DataFrame({"Count": vc, "Percentage (%)": pct}).to_string())

# ═════════════════════════════════════════════════════════════════════════════
# 4. PRODUCTS – SUMMARY
# ═════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("PRODUCTS — NUMERICAL SUMMARY")
print("=" * 60)
print(products[["cost_price", "selling_price", "stock_units"]].describe().round(2).to_string())

print("\n── Profit Margin by Category ──")
products["margin_%"] = ((products["selling_price"] - products["cost_price"])
                        / products["selling_price"] * 100).round(2)
print(products.groupby("category")["margin_%"].mean().sort_values(ascending=False).to_string())

# ═════════════════════════════════════════════════════════════════════════════
# 5. DATE RANGE & MISSING VALUES
# ═════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("DATE RANGES")
print("=" * 60)
print(f"  Orders     : {orders['order_date'].min().date()} → {orders['order_date'].max().date()}")
print(f"  Customers  : {customers['acquisition_date'].min().date()} → {customers['acquisition_date'].max().date()}")

print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)
for name, df in [("Orders", orders), ("Customers", customers), ("Products", products)]:
    missing = df.isnull().sum()
    if missing.sum() == 0:
        print(f"  {name}: No missing values ✓")
    else:
        print(f"  {name}:\n{missing[missing > 0]}")

print("\n✓ Descriptive statistics complete.")
