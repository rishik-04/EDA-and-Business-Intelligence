-- ============================================================
-- business_questions.sql
-- STEP 2 — SQL for Business Questions
-- 7 queries covering filtering, aggregation & multi-table joins
-- ============================================================
-- Run: sqlite3 data/eda_business.db < sql/business_questions.sql
-- ============================================================

.mode column
.headers ON
.separator " | "

-- ──────────────────────────────────────────────────────────────
-- Q1. What are the TOP 5 products by revenue in the last 6 months?
-- (Focuses on: JOIN, aggregation, date filtering, ORDER BY)
-- ──────────────────────────────────────────────────────────────
SELECT "Q1: Top 5 Products by Revenue (Last 6 Months)" AS [BUSINESS QUESTION];

SELECT
    p.product_name,
    p.category,
    COUNT(o.order_id)           AS total_orders,
    SUM(o.quantity)             AS units_sold,
    ROUND(SUM(o.total_amount), 2) AS total_revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE
    o.order_status != 'Cancelled'
    AND o.order_date >= DATE('now', '-6 months')
GROUP BY p.product_id, p.product_name, p.category
ORDER BY total_revenue DESC
LIMIT 5;


-- ──────────────────────────────────────────────────────────────
-- Q2. What is the monthly user acquisition trend?
-- (Focuses on: date functions, GROUP BY, ORDER BY)
-- ──────────────────────────────────────────────────────────────
SELECT "Q2: Monthly Customer Acquisition Trend" AS [BUSINESS QUESTION];

SELECT
    STRFTIME('%Y-%m', acquisition_date)  AS month,
    COUNT(customer_id)                   AS new_customers,
    ROUND(AVG(loyalty_score), 2)         AS avg_loyalty_score
FROM customers
GROUP BY month
ORDER BY month;


-- ──────────────────────────────────────────────────────────────
-- Q3. Which marketing channel drives the highest revenue per customer?
-- (Focuses on: multi-table JOIN, aggregation, HAVING)
-- ──────────────────────────────────────────────────────────────
SELECT "Q3: Revenue per Customer by Marketing Channel" AS [BUSINESS QUESTION];

SELECT
    c.marketing_channel,
    COUNT(DISTINCT c.customer_id)          AS total_customers,
    COUNT(o.order_id)                      AS total_orders,
    ROUND(SUM(o.total_amount), 2)          AS total_revenue,
    ROUND(SUM(o.total_amount)
          / COUNT(DISTINCT c.customer_id), 2) AS revenue_per_customer
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
    AND o.order_status NOT IN ('Cancelled', 'Returned')
GROUP BY c.marketing_channel
HAVING total_orders > 0
ORDER BY revenue_per_customer DESC;


-- ──────────────────────────────────────────────────────────────
-- Q4. What is the average order value (AOV) and cancellation rate by region?
-- (Focuses on: CASE-WHEN, aggregation, filtering)
-- ──────────────────────────────────────────────────────────────
SELECT "Q4: AOV and Cancellation Rate by Region" AS [BUSINESS QUESTION];

SELECT
    region,
    COUNT(order_id)                                          AS total_orders,
    ROUND(AVG(total_amount), 2)                              AS avg_order_value,
    ROUND(SUM(total_amount), 2)                              AS total_revenue,
    ROUND(
        100.0 * SUM(CASE WHEN order_status = 'Cancelled' THEN 1 ELSE 0 END)
        / COUNT(order_id), 2
    )                                                        AS cancellation_rate_pct
FROM orders
GROUP BY region
ORDER BY total_revenue DESC;


-- ──────────────────────────────────────────────────────────────
-- Q5. Who are the Top 10 highest-value customers (by lifetime spend)?
-- (Focuses on: multi-table JOIN, aggregation, subquery)
-- ──────────────────────────────────────────────────────────────
SELECT "Q5: Top 10 High-Value Customers (Lifetime Spend)" AS [BUSINESS QUESTION];

SELECT
    c.customer_id,
    c.city,
    c.age,
    c.marketing_channel,
    c.loyalty_score,
    COUNT(o.order_id)              AS total_orders,
    ROUND(SUM(o.total_amount), 2)  AS lifetime_spend,
    ROUND(AVG(o.total_amount), 2)  AS avg_order_value
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_status NOT IN ('Cancelled', 'Returned')
GROUP BY c.customer_id
ORDER BY lifetime_spend DESC
LIMIT 10;


-- ──────────────────────────────────────────────────────────────
-- Q6. Which product category has the best profit margin?
-- (Focuses on: derived column calculation, JOIN, GROUP BY)
-- ──────────────────────────────────────────────────────────────
SELECT "Q6: Profit Margin by Product Category" AS [BUSINESS QUESTION];

SELECT
    p.category,
    COUNT(o.order_id)                          AS total_orders,
    ROUND(SUM(o.quantity * p.cost_price), 2)   AS total_cost,
    ROUND(SUM(o.total_amount), 2)              AS total_revenue,
    ROUND(SUM(o.total_amount) - SUM(o.quantity * p.cost_price), 2) AS gross_profit,
    ROUND(
        100.0 * (SUM(o.total_amount) - SUM(o.quantity * p.cost_price))
        / SUM(o.total_amount), 2
    )                                          AS margin_pct
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE o.order_status NOT IN ('Cancelled', 'Returned')
GROUP BY p.category
ORDER BY margin_pct DESC;


-- ──────────────────────────────────────────────────────────────
-- Q7. What is the marketing ROI by channel?
--     (Revenue generated per ₹1 of marketing spend)
-- (Focuses on: aggregation, multi-table JOIN, computed KPI)
-- ──────────────────────────────────────────────────────────────
SELECT "Q7: Marketing ROI by Acquisition Channel" AS [BUSINESS QUESTION];

SELECT
    c.marketing_channel,
    ROUND(SUM(o.marketing_spend), 2)      AS total_ad_spend,
    ROUND(SUM(o.total_amount), 2)         AS attributed_revenue,
    ROUND(
        SUM(o.total_amount) / NULLIF(SUM(o.marketing_spend), 0), 2
    )                                     AS roi_ratio,   -- Revenue per ₹1 spent
    ROUND(
        100.0 * (SUM(o.total_amount) - SUM(o.marketing_spend))
        / NULLIF(SUM(o.marketing_spend), 0), 2
    )                                     AS roi_pct
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
WHERE o.order_status NOT IN ('Cancelled', 'Returned')
  AND o.marketing_spend > 0
GROUP BY c.marketing_channel
ORDER BY roi_ratio DESC;
