-- ============================================================
-- schema.sql
-- Database Schema for EDA & Business Intelligence Project
-- ============================================================

-- NOTE: Tables are auto-created by generate_data.py (SQLite).
-- This file documents the schema for reference / PostgreSQL use.

-- ──────────────────────────────────────────────────────────────
-- TABLE 1: customers
-- ──────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS customers (
    customer_id       TEXT PRIMARY KEY,          -- e.g. C0001
    age               INTEGER NOT NULL,           -- 18–64
    gender            TEXT,                       -- Male / Female / Other
    city              TEXT,                       -- Indian metro city
    marketing_channel TEXT,                       -- Organic, Paid Ads, etc.
    acquisition_date  DATE,                       -- YYYY-MM-DD
    loyalty_score     REAL                        -- 1.0 – 10.0
);

-- ──────────────────────────────────────────────────────────────
-- TABLE 2: products
-- ──────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS products (
    product_id    TEXT PRIMARY KEY,              -- e.g. P001
    product_name  TEXT NOT NULL,
    category      TEXT NOT NULL,                 -- Electronics, Clothing, etc.
    cost_price    REAL NOT NULL,                 -- Purchase cost (₹)
    selling_price REAL NOT NULL,                 -- Retail price (₹)
    stock_units   INTEGER                        -- Current inventory
);

-- ──────────────────────────────────────────────────────────────
-- TABLE 3: orders
-- ──────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS orders (
    order_id         TEXT PRIMARY KEY,           -- e.g. O00001
    customer_id      TEXT NOT NULL REFERENCES customers(customer_id),
    product_id       TEXT NOT NULL REFERENCES products(product_id),
    order_date       DATE NOT NULL,              -- YYYY-MM-DD
    quantity         INTEGER NOT NULL,
    unit_price       REAL NOT NULL,
    total_amount     REAL NOT NULL,              -- quantity × unit_price
    region           TEXT,                       -- North/South/East/West/Central
    order_status     TEXT,                       -- Delivered/Shipped/etc.
    marketing_spend  REAL                        -- Ad spend associated (₹)
);

-- ──────────────────────────────────────────────────────────────
-- Indexes for faster query performance
-- ──────────────────────────────────────────────────────────────
CREATE INDEX IF NOT EXISTS idx_orders_customer   ON orders(customer_id);
CREATE INDEX IF NOT EXISTS idx_orders_product    ON orders(product_id);
CREATE INDEX IF NOT EXISTS idx_orders_date       ON orders(order_date);
CREATE INDEX IF NOT EXISTS idx_orders_status     ON orders(order_status);
CREATE INDEX IF NOT EXISTS idx_products_category ON products(category);
