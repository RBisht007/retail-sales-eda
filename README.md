---
*Reviewed and updated project documentation.*
# Retail Sales & Profitability EDA (2014–2017)

An end-to-end Exploratory Data Analysis (EDA) of four years of US Superstore retail transactions (9,993 cleaned records) to uncover revenue trends, category profitability, discount thresholds, and regional performance gaps.---

---

---

## Executive KPIs
| Metric | Value |
| :--- | :--- |
| Total Sales | $2,296,919.49 |
| Total Profit | $286,409.08 |
| Overall Profit Margin | 12.47% |
| Total Unique Orders | 5,009 |
| Total Customers | 793 |
| Average Order Value (AOV) | $458.56 |

---

## Key Visual Insights

### 1. Yearly Growth & Q4 Seasonality
Annual profit nearly doubled from $49,556 (2014) to $93,439 (2017), with strong seasonal peaks in September, November, and December.

![Time Series Trends](visualizations/01_time_series_trends.png)

### 2. Category & Sub-Category Profitability
Technology (17.40% margin) and Office Supplies (17.04% margin) drive company profits, while Furniture generates $741,718 in sales at only a 2.49% margin due to loss-making sub-categories like Tables and Bookcases.

![Category Profitability](visualizations/02_category_profitability.png)

### 3. The "Discount Cliff" & Central Region Gap
Average profit turns sharply negative once discounts exceed 20%. Regionally, Central lags with a 7.92% margin despite generating over $501K in sales.

![Discount and Region Analysis](visualizations/03_discount_and_region.png)

---

## Project Structure
`text
retail-sales-eda/
├── data/
│   ├── raw/                  # Original Superstore dataset
│   └── processed/            # Cleaned dataset (superstore_cleaned.csv)
├── notebooks/
│   └── 01_retail_sales_eda.ipynb   # Full exploratory analysis & visualizations
├── reports/
│   └── executive_summary.md        # Business findings & strategic recommendations
├── src/
│   └── data_cleaning.py            # Modular data cleaning & feature engineering pipeline
├── visualizations/                 # Saved high-resolution (300 DPI) charts
├── requirements.txt                # Project dependencies
└── README.md
