# EDA Report — Business Intelligence Project

**Author:**  [Your Name]
**Date:**    [Date]
**Dataset:** E-Commerce Sales (Orders · Customers · Products)

---

## 1. Executive Summary

> _Summarise the 3–5 most important insights discovered during EDA in 2–3 sentences._

---

## 2. Dataset Overview

| Dataset   | Rows  | Columns | Date Range |
|-----------|-------|---------|------------|
| orders    | 5,000 | 10      | Jul 2023 – Jun 2024 |
| customers | 1,000 | 7       | Jan 2023 – Jun 2024 |
| products  | 50    | 6       | — |

### 2.1 Schema Relationships
- `orders.customer_id` → `customers.customer_id`
- `orders.product_id`  → `products.product_id`

---

## 3. Descriptive Statistics

### 3.1 Key Numerical Stats (Orders)

| Metric           | total_amount | unit_price | quantity | marketing_spend |
|------------------|-------------|------------|----------|-----------------|
| Mean             | —           | —          | —        | — |
| Median           | —           | —          | —        | — |
| Std Dev          | —           | —          | —        | — |
| Min              | —           | —          | —        | — |
| Max              | —           | —          | —        | — |
| Skewness         | —           | —          | —        | — |

> _Fill in values after running `01_descriptive_statistics.py`_

### 3.2 Missing Values
_Note any missing values found and how they were handled._

---

## 4. Univariate Analysis

### 4.1 Order Amount Distribution
![Histograms](plots/01_orders_numerical_histograms.png)

**Observations:**
- 
- 

### 4.2 Orders by Region & Status
![Bar charts](plots/02_orders_categorical_bars.png)

**Observations:**
- Dominant region: ___
- Most common status: ___

### 4.3 Customer Demographics
![Demographics](plots/03_customer_demographics.png)

**Observations:**
- Age range: ___
- Largest acquisition channel: ___

### 4.4 Revenue by Category
![Revenue](plots/04_revenue_by_category.png)

**Observations:**
- Top revenue category: ___

### 4.5 Monthly Trend
![Trend](plots/05_monthly_trend.png)

**Observations:**
- Seasonality observed: ___

---

## 5. SQL Business Insights (Step 2)

### Q1 — Top 5 Products by Revenue (Last 6 Months)
| Product | Category | Orders | Units | Revenue |
|---------|----------|--------|-------|---------|
| | | | | |

**Insight:** 

### Q2 — Monthly Acquisition Trend
**Insight:** 

### Q3 — Revenue per Customer by Channel
**Insight:** 

### Q4 — AOV & Cancellation Rate by Region
**Insight:** 

### Q5 — Top 10 High-Value Customers
**Insight:** 

### Q6 — Profit Margin by Category
**Insight:** 

### Q7 — Marketing ROI by Channel
**Insight:** 

---

## 6. Multivariate Analysis (Step 3)

### 6.1 Correlation Heatmap
![Heatmap](plots/06_correlation_heatmap.png)

**Key Correlations:**
- `total_amount` vs `unit_price`: r = ___
- `marketing_spend` vs `total_amount`: r = ___
- `age` vs `loyalty_score`: r = ___

### 6.2 Marketing Spend vs Sales
![Scatter](plots/07_marketing_vs_sales_scatter.png)

**Observations:**

### 6.3 Age vs Customer Spend
![Scatter](plots/08_age_vs_spend_scatter.png)

**Observations:**

### 6.4 Pair Plot
![Pair plot](plots/09_pair_plot.png)

**Observations:**

### 6.5 Box Plots by Region & Category
![Box plots](plots/10_boxplots_region_category.png)

**Observations:**

### 6.6 Revenue Heatmap (Region × Category)
![Pivot heatmap](plots/11_region_category_heatmap.png)

**Observations:**

---

## 7. Key Findings & Recommendations

| # | Finding | Recommendation |
|---|---------|---------------|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |

---

## 8. Next Steps
- [ ] Build interactive dashboard (Power BI / Tableau / Plotly Dash)
- [ ] Predictive modelling: churn prediction, revenue forecasting
- [ ] A/B test marketing channels based on ROI findings
- [ ] Deep-dive on high-cancellation regions

---

*Report generated with Python · pandas · matplotlib · seaborn · SQLite*
