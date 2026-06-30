# Static KPI Dashboard Mock-up — Business Intelligence
**Step 4 | Tool: PowerPoint / Google Slides / Excel**

---

## Dashboard Layout (3-Row Grid)

```
┌─────────────────────────────────────────────────────────────────────────┐
│  📊  BUSINESS PERFORMANCE DASHBOARD           Period: Jul 2023–Jun 2024 │
├──────────────┬──────────────┬──────────────┬──────────────┬─────────────┤
│  Total       │   Total      │  Avg Order   │  Cancellation│ Active      │
│  Revenue     │  Orders      │  Value (AOV) │  Rate        │ Customers   │
│  ₹X.XX Cr    │   5,000      │  ₹X,XXX      │  7.0%        │   X,XXX     │
│  ↑ 12% MoM   │  ↑ 8% MoM   │  ↑ 3% MoM   │  ↓ 1% MoM   │ ↑ 15% MoM  │
├──────────────┴──────────────┴──────────────┴──────────────┴─────────────┤
│  [LINE CHART]                          │  [DONUT CHART]                  │
│  Monthly Revenue & Orders Trend        │  Revenue by Category            │
│  (Dual axis: bars + line)              │  Electronics | Clothing | etc.  │
│  Jul 2023 → Jun 2024                   │                                 │
├────────────────────────────────────────┼─────────────────────────────────┤
│  [BAR CHART — HORIZONTAL]              │  [HEATMAP TABLE]                │
│  Top 5 Products by Revenue             │  Region × Category Revenue      │
│                                        │  North/South/East/West/Central  │
├────────────────────────────────────────┼─────────────────────────────────┤
│  [BAR CHART]                           │  [TABLE]                        │
│  Marketing ROI by Channel              │  Top 10 Customers               │
│  Organic | Paid Ads | Email | etc.     │  ID | City | Spend | Orders     │
└────────────────────────────────────────┴─────────────────────────────────┘
```

---

## KPI Definitions

| KPI | Formula | Target | Source |
|-----|---------|--------|--------|
| **Total Revenue** | SUM(total_amount) — excl. Cancelled | ₹XX Cr | orders |
| **Average Order Value (AOV)** | Total Revenue ÷ Delivered Orders | ₹2,500+ | orders |
| **Cancellation Rate** | Cancelled ÷ Total Orders × 100 | < 5% | orders |
| **Customer Acquisition Cost (CAC)** | Marketing Spend ÷ New Customers | < ₹500 | orders + customers |
| **Marketing ROI** | Revenue ÷ Marketing Spend | > 5× | orders + customers |
| **Revenue per Category** | SUM(total_amount) GROUP BY category | Ranked | orders + products |
| **Monthly Growth Rate** | (Current − Prev) ÷ Prev × 100 | > 5% MoM | orders |
| **Loyalty Score Avg** | AVG(loyalty_score) | > 7.0 | customers |

---

## Slide-by-Slide Plan (PowerPoint)

### Slide 1 — Title Slide
- Project title, your name, date, logo

### Slide 2 — Executive Summary
- 5 bullet insights (one per KPI)

### Slide 3 — KPI Scorecards (Row 1 of dashboard)
- 5 metric tiles with current value + MoM change arrow

### Slide 4 — Revenue Trend (Monthly)
- Dual-axis chart: bar = order count, line = revenue

### Slide 5 — Revenue by Category (Donut)
- Donut chart + table with % share

### Slide 6 — Top 5 Products
- Horizontal bar chart, colour-coded by category

### Slide 7 — Region × Category Heatmap
- Conditional-formatted table (green = high, red = low)

### Slide 8 — Marketing Channel ROI
- Grouped bar chart: ad spend vs revenue vs ROI ratio

### Slide 9 — Customer Insights
- Age histogram + acquisition channel bars + top 10 table

### Slide 10 — Recommendations & Next Steps
- 4–5 data-driven action items

---

## Colour Scheme
| Element | Hex |
|---------|-----|
| Primary | `#1E3A5F` (dark navy) |
| Accent  | `#2196F3` (blue) |
| Positive | `#4CAF50` (green) |
| Negative | `#F44336` (red) |
| Background | `#F5F7FA` |
| Text | `#212121` |

---

## Tools to Build
- **PowerPoint / Google Slides** — static mock-up (this deliverable)
- **Excel / Google Sheets** — linked pivot tables + charts
- **Future**: Power BI or Plotly Dash for interactive version
