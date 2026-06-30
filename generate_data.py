"""
generate_data.py
----------------
Generates three realistic CSV datasets and an SQLite DB for the EDA project:
  - customers.csv   (1,000 rows)
  - products.csv    (50 rows)
  - orders.csv      (5,000 rows)
  - eda_business.db (SQLite database with all three tables)
"""

import pandas as pd
import numpy as np
import sqlite3
import os
from datetime import datetime, timedelta
import random

random.seed(42)
np.random.seed(42)

# ── Output directory ─────────────────────────────────────────────────────────
OUT_DIR = os.path.dirname(os.path.abspath(__file__))

# ── Helper: random dates ──────────────────────────────────────────────────────
def random_dates(start: str, end: str, n: int) -> pd.Series:
    start_dt = datetime.strptime(start, "%Y-%m-%d")
    end_dt   = datetime.strptime(end,   "%Y-%m-%d")
    delta    = (end_dt - start_dt).days
    return pd.Series(
        [start_dt + timedelta(days=random.randint(0, delta)) for _ in range(n)]
    )

# ─────────────────────────────────────────────────────────────────────────────
# 1. CUSTOMERS  (1 000 rows)
# ─────────────────────────────────────────────────────────────────────────────
N_CUSTOMERS = 1_000

cities    = ["Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai",
             "Pune", "Kolkata", "Ahmedabad", "Jaipur", "Surat"]
channels  = ["Organic", "Paid Ads", "Email", "Referral", "Social Media"]
genders   = ["Male", "Female", "Other"]

customers = pd.DataFrame({
    "customer_id":      [f"C{str(i).zfill(4)}" for i in range(1, N_CUSTOMERS + 1)],
    "age":              np.random.randint(18, 65, N_CUSTOMERS),
    "gender":           np.random.choice(genders,   N_CUSTOMERS, p=[0.52, 0.44, 0.04]),
    "city":             np.random.choice(cities,    N_CUSTOMERS),
    "marketing_channel":np.random.choice(channels,  N_CUSTOMERS, p=[0.30, 0.25, 0.20, 0.15, 0.10]),
    "acquisition_date": random_dates("2023-01-01", "2024-06-30", N_CUSTOMERS),
    "loyalty_score":    np.round(np.random.uniform(1, 10, N_CUSTOMERS), 1),
})

customers.to_csv(os.path.join(OUT_DIR, "customers.csv"), index=False)
print(f"✓ customers.csv  ({len(customers)} rows)")

# ─────────────────────────────────────────────────────────────────────────────
# 2. PRODUCTS  (50 rows)
# ─────────────────────────────────────────────────────────────────────────────
categories = {
    "Electronics":  ["Laptop", "Smartphone", "Tablet", "Headphones", "Smartwatch",
                     "Camera", "Speaker", "Keyboard", "Mouse", "Monitor"],
    "Clothing":     ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Dress",
                     "Kurta", "Saree", "Shorts", "Hoodie", "Formal Shirt"],
    "Home & Kitchen":["Air Purifier", "Mixer Grinder", "Water Purifier", "Vacuum Cleaner",
                     "Pressure Cooker", "LED Bulb", "Curtains", "Sofa", "Bed Frame", "Mattress"],
    "Books":        ["Self-Help Book", "Fiction Novel", "Data Science Guide", "Business Strategy",
                     "History Atlas", "Children's Story", "Comic Book", "Cook Book",
                     "Science Fiction", "Biography"],
    "Sports":       ["Yoga Mat", "Dumbbells", "Cricket Bat", "Football", "Badminton Racket",
                     "Cycling Helmet", "Running Shoes", "Jump Rope", "Gym Gloves", "Water Bottle"],
}

product_rows = []
pid = 1
for cat, items in categories.items():
    for item in items:
        cost  = round(np.random.uniform(100, 5000), 2)
        price = round(cost * np.random.uniform(1.15, 2.0), 2)
        product_rows.append({
            "product_id":   f"P{str(pid).zfill(3)}",
            "product_name": item,
            "category":     cat,
            "cost_price":   cost,
            "selling_price": price,
            "stock_units":  np.random.randint(10, 500),
        })
        pid += 1

products = pd.DataFrame(product_rows)
products.to_csv(os.path.join(OUT_DIR, "products.csv"), index=False)
print(f"✓ products.csv   ({len(products)} rows)")

# ─────────────────────────────────────────────────────────────────────────────
# 3. ORDERS  (5 000 rows)
# ─────────────────────────────────────────────────────────────────────────────
N_ORDERS = 5_000

regions   = ["North", "South", "East", "West", "Central"]
statuses  = ["Delivered", "Shipped", "Processing", "Cancelled", "Returned"]

order_customer_ids = np.random.choice(customers["customer_id"], N_ORDERS)
order_product_ids  = np.random.choice(products["product_id"],   N_ORDERS)

# Merge selling price for each ordered product
price_map = products.set_index("product_id")["selling_price"].to_dict()
qty       = np.random.randint(1, 6, N_ORDERS)
unit_price= np.array([price_map[p] for p in order_product_ids])

orders = pd.DataFrame({
    "order_id":      [f"O{str(i).zfill(5)}" for i in range(1, N_ORDERS + 1)],
    "customer_id":   order_customer_ids,
    "product_id":    order_product_ids,
    "order_date":    random_dates("2023-07-01", "2024-06-30", N_ORDERS),
    "quantity":      qty,
    "unit_price":    np.round(unit_price, 2),
    "total_amount":  np.round(qty * unit_price, 2),
    "region":        np.random.choice(regions,  N_ORDERS, p=[0.25, 0.25, 0.20, 0.20, 0.10]),
    "order_status":  np.random.choice(statuses, N_ORDERS, p=[0.65, 0.15, 0.08, 0.07, 0.05]),
    "marketing_spend": np.round(np.random.uniform(0, 500, N_ORDERS), 2),
})

orders.to_csv(os.path.join(OUT_DIR, "orders.csv"), index=False)
print(f"✓ orders.csv     ({len(orders)} rows)")

# ─────────────────────────────────────────────────────────────────────────────
# 4. SQLITE DATABASE
# ─────────────────────────────────────────────────────────────────────────────
db_path = os.path.join(OUT_DIR, "eda_business.db")
conn    = sqlite3.connect(db_path)

customers.to_sql("customers", conn, if_exists="replace", index=False)
products.to_sql("products",   conn, if_exists="replace", index=False)
orders.to_sql("orders",       conn, if_exists="replace", index=False)

conn.commit()
conn.close()
print(f"✓ eda_business.db (SQLite — tables: customers, products, orders)")
print("\nAll files generated successfully in:", OUT_DIR)
