"""
03_multivariate_analysis.py
----------------------------
STEP 3 – Multivariate Analysis & Correlation
Creates:
  - Correlation heatmap (numerical features)
  - Scatter plots (marketing spend vs sales, age vs total spend)
  - Pair plot (all key numerical features)
  - Box plots (total_amount by region, by category)
  - Pivot heatmap (region × category revenue)

Charts saved to reports/plots/
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ── Paths ────────────────────────────────────────────────────────────────────
BASE_DIR  = os.path.join(os.path.dirname(__file__), "..")
DATA_DIR  = os.path.join(BASE_DIR, "data")
PLOTS_DIR = os.path.join(BASE_DIR, "reports", "plots")
os.makedirs(PLOTS_DIR, exist_ok=True)

sns.set_theme(style="whitegrid", palette="muted", font_scale=1.1)

# ── Load & Merge ──────────────────────────────────────────────────────────────
orders    = pd.read_csv(os.path.join(DATA_DIR, "orders.csv"),    parse_dates=["order_date"])
customers = pd.read_csv(os.path.join(DATA_DIR, "customers.csv"), parse_dates=["acquisition_date"])
products  = pd.read_csv(os.path.join(DATA_DIR, "products.csv"))

# Master merged dataframe
df = (orders
      .merge(customers[["customer_id", "age", "gender", "city",
                         "marketing_channel", "loyalty_score"]], on="customer_id")
      .merge(products[["product_id", "category", "cost_price"]], on="product_id"))

df["profit"]    = (df["unit_price"] - df["cost_price"]) * df["quantity"]
df["order_month"] = df["order_date"].dt.to_period("M").astype(str)

# ═════════════════════════════════════════════════════════════════════════════
# PLOT 6 – Correlation Heatmap
# ═════════════════════════════════════════════════════════════════════════════
num_cols = ["age", "loyalty_score", "quantity", "unit_price",
            "total_amount", "marketing_spend", "profit"]

corr = df[num_cols].corr()

fig, ax = plt.subplots(figsize=(10, 8))
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="coolwarm",
            center=0, vmin=-1, vmax=1, linewidths=0.5, ax=ax,
            annot_kws={"size": 10})
ax.set_title("Correlation Heatmap — Numerical Features", fontsize=14, fontweight="bold")
plt.tight_layout()
path = os.path.join(PLOTS_DIR, "06_correlation_heatmap.png")
plt.savefig(path, dpi=150, bbox_inches="tight")
plt.close()
print(f"✓ Saved: {path}")

# ═════════════════════════════════════════════════════════════════════════════
# PLOT 7 – Scatter: Marketing Spend vs Total Amount (by Region)
# ═════════════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(10, 6))
regions = df["region"].unique()
palette = sns.color_palette("muted", len(regions))

for region, color in zip(sorted(regions), palette):
    sub = df[df["region"] == region]
    ax.scatter(sub["marketing_spend"], sub["total_amount"],
               alpha=0.5, s=20, color=color, label=region)

# Trend line
z = np.polyfit(df["marketing_spend"], df["total_amount"], 1)
p = np.poly1d(z)
x_range = np.linspace(df["marketing_spend"].min(), df["marketing_spend"].max(), 100)
ax.plot(x_range, p(x_range), "r--", linewidth=2, label="Trend Line")

ax.set_xlabel("Marketing Spend (₹)")
ax.set_ylabel("Total Order Amount (₹)")
ax.set_title("Marketing Spend vs Sales Amount (by Region)", fontsize=14, fontweight="bold")
ax.legend(title="Region", fontsize=9)
plt.tight_layout()
path = os.path.join(PLOTS_DIR, "07_marketing_vs_sales_scatter.png")
plt.savefig(path, dpi=150, bbox_inches="tight")
plt.close()
print(f"✓ Saved: {path}")

# ═════════════════════════════════════════════════════════════════════════════
# PLOT 8 – Scatter: Customer Age vs Total Spend (by Gender)
# ═════════════════════════════════════════════════════════════════════════════
cust_spend = df.groupby(["customer_id", "age", "gender"])["total_amount"].sum().reset_index()

fig, ax = plt.subplots(figsize=(10, 6))
for gender, color in zip(["Male", "Female", "Other"],
                          sns.color_palette("muted", 3)):
    sub = cust_spend[cust_spend["gender"] == gender]
    ax.scatter(sub["age"], sub["total_amount"],
               alpha=0.6, s=30, color=color, label=gender)

ax.set_xlabel("Customer Age")
ax.set_ylabel("Total Spend (₹)")
ax.set_title("Customer Age vs Total Spend (by Gender)", fontsize=14, fontweight="bold")
ax.legend(title="Gender")
plt.tight_layout()
path = os.path.join(PLOTS_DIR, "08_age_vs_spend_scatter.png")
plt.savefig(path, dpi=150, bbox_inches="tight")
plt.close()
print(f"✓ Saved: {path}")

# ═════════════════════════════════════════════════════════════════════════════
# PLOT 9 – Pair Plot (key numerical features, sample 500 rows)
# ═════════════════════════════════════════════════════════════════════════════
sample = df[["total_amount", "quantity", "marketing_spend",
             "loyalty_score", "category"]].sample(500, random_state=42)

pair_grid = sns.pairplot(sample, hue="category", plot_kws={"alpha": 0.5, "s": 15},
                          diag_kind="kde")
pair_grid.fig.suptitle("Pair Plot — Key Numerical Features (n=500)", y=1.02,
                        fontsize=14, fontweight="bold")
path = os.path.join(PLOTS_DIR, "09_pair_plot.png")
pair_grid.fig.savefig(path, dpi=120, bbox_inches="tight")
plt.close()
print(f"✓ Saved: {path}")

# ═════════════════════════════════════════════════════════════════════════════
# PLOT 10 – Box Plots: Total Amount by Region & Category
# ═════════════════════════════════════════════════════════════════════════════
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle("Order Amount Distribution", fontsize=14, fontweight="bold")

sns.boxplot(data=df, x="region",   y="total_amount", ax=axes[0], palette="muted")
axes[0].set_title("By Region")
axes[0].set_xlabel("Region")
axes[0].set_ylabel("Total Amount (₹)")

sns.boxplot(data=df, x="category", y="total_amount", ax=axes[1], palette="muted")
axes[1].set_title("By Category")
axes[1].set_xlabel("Category")
axes[1].set_ylabel("Total Amount (₹)")
axes[1].tick_params(axis="x", rotation=25)

plt.tight_layout()
path = os.path.join(PLOTS_DIR, "10_boxplots_region_category.png")
plt.savefig(path, dpi=150, bbox_inches="tight")
plt.close()
print(f"✓ Saved: {path}")

# ═════════════════════════════════════════════════════════════════════════════
# PLOT 11 – Pivot Heatmap: Region × Category Revenue
# ═════════════════════════════════════════════════════════════════════════════
pivot = df.groupby(["region", "category"])["total_amount"].sum().unstack() / 1e3

fig, ax = plt.subplots(figsize=(12, 6))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlOrRd", linewidths=0.5,
            ax=ax, annot_kws={"size": 9})
ax.set_title("Revenue (₹ Thousands) — Region × Product Category",
             fontsize=14, fontweight="bold")
ax.set_xlabel("Product Category")
ax.set_ylabel("Region")
plt.tight_layout()
path = os.path.join(PLOTS_DIR, "11_region_category_heatmap.png")
plt.savefig(path, dpi=150, bbox_inches="tight")
plt.close()
print(f"✓ Saved: {path}")

# ═════════════════════════════════════════════════════════════════════════════
# Print Key Correlation Insights
# ═════════════════════════════════════════════════════════════════════════════
print("\n── Top Correlations with Total Amount ──")
corr_series = corr["total_amount"].drop("total_amount").abs().sort_values(ascending=False)
for var, val in corr_series.items():
    print(f"  {var:20s}: {val:.3f}")

print("\n✓ All multivariate plots saved to reports/plots/")
