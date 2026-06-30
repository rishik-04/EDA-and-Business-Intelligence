"""
02_univariate_analysis.py
--------------------------
STEP 1 – Univariate Visualizations
Creates histograms and bar charts for all key numerical and categorical
fields. Charts are saved to reports/plots/.

Run AFTER: python eda/01_descriptive_statistics.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import os

# ── Paths ────────────────────────────────────────────────────────────────────
BASE_DIR   = os.path.join(os.path.dirname(__file__), "..")
DATA_DIR   = os.path.join(BASE_DIR, "data")
PLOTS_DIR  = os.path.join(BASE_DIR, "reports", "plots")
os.makedirs(PLOTS_DIR, exist_ok=True)

# ── Style ────────────────────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="muted", font_scale=1.1)
COLORS = sns.color_palette("muted")

# ── Load Data ─────────────────────────────────────────────────────────────────
orders    = pd.read_csv(os.path.join(DATA_DIR, "orders.csv"),    parse_dates=["order_date"])
customers = pd.read_csv(os.path.join(DATA_DIR, "customers.csv"), parse_dates=["acquisition_date"])
products  = pd.read_csv(os.path.join(DATA_DIR, "products.csv"))

# Add month column for trend analysis
orders["order_month"] = orders["order_date"].dt.to_period("M").astype(str)

# ═════════════════════════════════════════════════════════════════════════════
# PLOT 1 – Histograms: Numerical fields in Orders
# ═════════════════════════════════════════════════════════════════════════════
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Orders — Numerical Distributions", fontsize=16, fontweight="bold")

num_fields = [
    ("total_amount",    "Total Order Amount (₹)", COLORS[0]),
    ("unit_price",      "Unit Price (₹)",          COLORS[1]),
    ("quantity",        "Quantity per Order",       COLORS[2]),
    ("marketing_spend", "Marketing Spend (₹)",      COLORS[3]),
]

for ax, (col, label, color) in zip(axes.flat, num_fields):
    ax.hist(orders[col], bins=30, color=color, edgecolor="white", linewidth=0.5)
    ax.axvline(orders[col].mean(),   color="red",    linestyle="--", linewidth=1.5, label=f"Mean: {orders[col].mean():.0f}")
    ax.axvline(orders[col].median(), color="orange", linestyle="-",  linewidth=1.5, label=f"Median: {orders[col].median():.0f}")
    ax.set_xlabel(label)
    ax.set_ylabel("Frequency")
    ax.legend(fontsize=9)

plt.tight_layout()
path = os.path.join(PLOTS_DIR, "01_orders_numerical_histograms.png")
plt.savefig(path, dpi=150, bbox_inches="tight")
plt.close()
print(f"✓ Saved: {path}")

# ═════════════════════════════════════════════════════════════════════════════
# PLOT 2 – Bar Charts: Categorical fields in Orders
# ═════════════════════════════════════════════════════════════════════════════
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Orders — Categorical Distributions", fontsize=16, fontweight="bold")

for ax, col, title in zip(axes,
                           ["region", "order_status"],
                           ["Orders by Region", "Orders by Status"]):
    vc = orders[col].value_counts()
    bars = ax.bar(vc.index, vc.values, color=COLORS, edgecolor="white")
    ax.bar_label(bars, fmt="%d", padding=3)
    ax.set_title(title)
    ax.set_xlabel(col.replace("_", " ").title())
    ax.set_ylabel("Count")

plt.tight_layout()
path = os.path.join(PLOTS_DIR, "02_orders_categorical_bars.png")
plt.savefig(path, dpi=150, bbox_inches="tight")
plt.close()
print(f"✓ Saved: {path}")

# ═════════════════════════════════════════════════════════════════════════════
# PLOT 3 – Customer Demographics
# ═════════════════════════════════════════════════════════════════════════════
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Customer Demographics", fontsize=16, fontweight="bold")

# Age distribution
axes[0, 0].hist(customers["age"], bins=20, color=COLORS[0], edgecolor="white")
axes[0, 0].axvline(customers["age"].mean(), color="red", linestyle="--", label=f"Mean: {customers['age'].mean():.1f}")
axes[0, 0].set_title("Age Distribution")
axes[0, 0].set_xlabel("Age")
axes[0, 0].legend()

# Gender
vc = customers["gender"].value_counts()
axes[0, 1].pie(vc.values, labels=vc.index, autopct="%1.1f%%",
               colors=COLORS[:len(vc)], startangle=90)
axes[0, 1].set_title("Gender Split")

# City
vc = customers["city"].value_counts()
axes[1, 0].barh(vc.index, vc.values, color=COLORS)
axes[1, 0].set_title("Customers by City")
axes[1, 0].set_xlabel("Count")

# Marketing channel
vc = customers["marketing_channel"].value_counts()
bars = axes[1, 1].bar(vc.index, vc.values, color=COLORS, edgecolor="white")
axes[1, 1].bar_label(bars, fmt="%d", padding=3)
axes[1, 1].set_title("Acquisition Channel")
axes[1, 1].set_xticklabels(vc.index, rotation=20, ha="right")

plt.tight_layout()
path = os.path.join(PLOTS_DIR, "03_customer_demographics.png")
plt.savefig(path, dpi=150, bbox_inches="tight")
plt.close()
print(f"✓ Saved: {path}")

# ═════════════════════════════════════════════════════════════════════════════
# PLOT 4 – Revenue by Category (Bar chart)
# ═════════════════════════════════════════════════════════════════════════════
merged     = orders.merge(products[["product_id", "category"]], on="product_id")
cat_rev    = merged.groupby("category")["total_amount"].sum().sort_values(ascending=True)

fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.barh(cat_rev.index, cat_rev.values / 1e6, color=COLORS[:len(cat_rev)])
ax.bar_label(bars, fmt="₹%.2fM", padding=4)
ax.set_title("Total Revenue by Product Category", fontsize=14, fontweight="bold")
ax.set_xlabel("Revenue (₹ Millions)")
plt.tight_layout()
path = os.path.join(PLOTS_DIR, "04_revenue_by_category.png")
plt.savefig(path, dpi=150, bbox_inches="tight")
plt.close()
print(f"✓ Saved: {path}")

# ═════════════════════════════════════════════════════════════════════════════
# PLOT 5 – Monthly Order Trend
# ═════════════════════════════════════════════════════════════════════════════
monthly = orders.groupby("order_month").agg(
    orders=("order_id", "count"),
    revenue=("total_amount", "sum")
).reset_index()

fig, ax1 = plt.subplots(figsize=(14, 5))
ax2 = ax1.twinx()

ax1.bar(monthly["order_month"], monthly["orders"], color=COLORS[0], alpha=0.7, label="Order Count")
ax2.plot(monthly["order_month"], monthly["revenue"] / 1e3, color=COLORS[1],
         marker="o", linewidth=2, label="Revenue (₹K)")

ax1.set_xlabel("Month")
ax1.set_ylabel("Number of Orders", color=COLORS[0])
ax2.set_ylabel("Revenue (₹ Thousands)", color=COLORS[1])
ax1.set_xticklabels(monthly["order_month"], rotation=45, ha="right")
ax1.set_title("Monthly Orders & Revenue Trend", fontsize=14, fontweight="bold")

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left")

plt.tight_layout()
path = os.path.join(PLOTS_DIR, "05_monthly_trend.png")
plt.savefig(path, dpi=150, bbox_inches="tight")
plt.close()
print(f"✓ Saved: {path}")

print("\n✓ All univariate plots saved to reports/plots/")
