# Retail Sales — Exploratory Data Analysis

A complete EDA pipeline on a 50,000-row retail transactions dataset, covering data cleaning, transformation, trend analysis, and insight generation using Python and Pandas.

---

## Project Overview

| Item | Detail |
|------|--------|
| Dataset | 50,200 rows (with injected nulls & duplicates) |
| Date range | Jan 2023 – Dec 2024 |
| Tools | Python, Pandas, NumPy |
| Output | Clean CSV + full analysis report |

---

## Key Findings

- **Electronics dominates** revenue at 83.2% share — driven by Laptop (₹44.97 Cr) and Smartphone (₹17.85 Cr)
- **62.1% of orders** include a discount — heavy discounting concentrated in Q4
- **South region** leads revenue at ₹18.78 Cr with the highest average order value (₹19,293)
- **Retail segment** marginally outperforms Online and Wholesale in both orders and revenue
- **200 duplicate rows** and **1,522 null values** detected and handled in the cleaning phase

---

## Project Structure

```
retail-sales-eda/
├── data/
│   ├── retail_sales_raw.csv       # Raw dataset (50,200 rows with nulls & duplicates)
│   └── retail_sales_clean.csv     # Cleaned dataset (50,000 rows)
├── src/
│   ├── generate_data.py           # Script to generate the raw dataset
│   └── eda.py                     # Full EDA pipeline
├── requirements.txt
└── README.md
```

---

## How to Run

```bash
# 1. Clone the repo and navigate to this project
cd retail-sales-eda

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate the raw dataset (already included — skip if data/ exists)
python src/generate_data.py

# 4. Run the full EDA
python src/eda.py
```

---

## Data Dictionary

| Column | Type | Description |
|--------|------|-------------|
| order_id | string | Unique order identifier (ORD-XXXXXX) |
| date | date | Order date (YYYY-MM-DD) |
| product | string | Product name |
| category | string | Product category |
| region | string | Sales region (North/South/East/West/Central) |
| customer_segment | string | Retail / Wholesale / Online |
| quantity | int | Units ordered |
| unit_price | int | Price per unit (INR) |
| discount | float | Discount applied (0.0–1.0) |
| revenue | float | Net revenue = unit_price × quantity × (1 − discount) |

---

## Data Cleaning Steps

1. **Duplicate removal** — `df.drop_duplicates()` → removed 200 rows
2. **Null imputation** — `region` and `customer_segment` nulls filled with `"Unknown"`
3. **Type casting** — `date` column parsed to datetime
4. **Feature engineering** — Added `year`, `month`, `month_name`, `quarter`, `discount_band`

---

## Skills Demonstrated

- Data loading and inspection with Pandas
- Null value detection and imputation strategies
- Duplicate row identification and removal
- Group-by aggregations for multi-dimensional analysis
- Time-series slicing and period-over-period comparison
- Derived column creation and categorical binning
- Structured documentation and reproducible analysis
