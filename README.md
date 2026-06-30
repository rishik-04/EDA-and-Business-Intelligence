# Exploratory Data Analysis (EDA) & Business Intelligence Project

## Objective
To uncover patterns, trends, and relationships within the data and develop proficiency in SQL for data extraction and basic dashboarding.

---

## Project Structure

```
eda_bi_project/
├── README.md
├── requirements.txt
├── data/
│   ├── generate_data.py        # Script to generate sample datasets
│   ├── orders.csv              # Generated: Sales/Orders data
│   ├── customers.csv           # Generated: Customer profiles
│   └── products.csv            # Generated: Product catalog
├── eda/
│   ├── 01_descriptive_statistics.py   # Step 1: Summary stats
│   ├── 02_univariate_analysis.py      # Step 1: Histograms & bar charts
│   └── 03_multivariate_analysis.py    # Step 3: Correlation & heatmaps
├── sql/
│   ├── schema.sql                     # Database schema & table creation
│   └── business_questions.sql         # Step 2: 7 business SQL queries
├── reports/
│   └── eda_report_template.md         # EDA report write-up template
└── dashboard/
    └── kpi_mockup.md                  # Step 4: KPI dashboard plan
```

---

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate Sample Data
```bash
cd data
python generate_data.py
```
This creates `orders.csv`, `customers.csv`, and `products.csv`.

### 3. Load Data into SQLite (for SQL queries)
```bash
python data/generate_data.py  # also creates eda_business.db
```

### 4. Run EDA Scripts (in order)
```bash
python eda/01_descriptive_statistics.py
python eda/02_univariate_analysis.py
python eda/03_multivariate_analysis.py
```

### 5. Run SQL Business Queries
```bash
sqlite3 data/eda_business.db < sql/business_questions.sql
```

---

## Steps Overview

| Step | Task | Output |
|------|------|--------|
| 1 | Descriptive Stats & Univariate Analysis | Summary tables, histograms, bar charts |
| 2 | SQL for Business Questions | 7 query results answering business KPIs |
| 3 | Multivariate Analysis & Correlation | Heatmaps, scatter plots, pair plots |
| 4 | Static Dashboard Mock-up | KPI dashboard design document |

---

## Deliverables
- **GitHub**: EDA report (`reports/eda_report_template.md`), SQL queries with results (`sql/business_questions.sql`)
- **LinkedIn Video**: 5–7 min showcase of key insights and complex queries
