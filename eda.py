"""
eda.py
Retail Sales Exploratory Data Analysis
--------------------------------------
Performs full EDA pipeline:
  1. Data Loading & Inspection
  2. Data Cleaning (nulls, duplicates, type casting)
  3. Revenue trend analysis (monthly)
  4. Category & product breakdown
  5. Regional performance
  6. Discount impact analysis
  7. Customer segment comparison
  8. Key insights summary

Run:
    python src/eda.py
"""

import pandas as pd
import numpy as np
import os

# ── 1. Load & Inspect ────────────────────────────────────────────
print("=" * 60)
print("RETAIL SALES — EXPLORATORY DATA ANALYSIS")
print("=" * 60)

df = pd.read_csv("data/retail_sales_raw.csv", parse_dates=["date"])
print(f"\n[1] RAW DATA LOADED")
print(f"    Shape         : {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"    Date range    : {df['date'].min().date()} → {df['date'].max().date()}")
print(f"    Missing values:\n{df.isnull().sum()[df.isnull().sum() > 0].to_string()}")
print(f"    Duplicate rows: {df.duplicated().sum()}")
print(f"\n    Data types:\n{df.dtypes.to_string()}")

# ── 2. Clean ─────────────────────────────────────────────────────
print(f"\n[2] CLEANING")

rows_before = len(df)
df.drop_duplicates(inplace=True)
print(f"    Duplicates removed : {rows_before - len(df)}")

df["region"]           = df["region"].fillna("Unknown")
df["customer_segment"] = df["customer_segment"].fillna("Unknown")
print(f"    Nulls filled (region, customer_segment) with 'Unknown'")

df["year"]  = df["date"].dt.year
df["month"] = df["date"].dt.month
df["month_name"] = df["date"].dt.strftime("%b")
df["quarter"] = df["date"].dt.quarter.map({1:"Q1", 2:"Q2", 3:"Q3", 4:"Q4"})

print(f"    Added columns: year, month, month_name, quarter")
print(f"    Clean shape   : {df.shape[0]:,} rows × {df.shape[1]} columns")

df.to_csv("data/retail_sales_clean.csv", index=False)
print(f"    Clean data saved → data/retail_sales_clean.csv")

# ── 3. Revenue Trends ────────────────────────────────────────────
print(f"\n[3] MONTHLY REVENUE TREND")
monthly = (
    df.groupby(["year", "month", "month_name"])["revenue"]
    .sum()
    .reset_index()
    .sort_values(["year", "month"])
)
monthly["revenue_lakh"] = (monthly["revenue"] / 1e5).round(2)
print(monthly[["year", "month_name", "revenue_lakh"]].to_string(index=False))

# Q4 vs rest
q4_rev  = df[df["quarter"] == "Q4"]["revenue"].sum()
tot_rev = df["revenue"].sum()
q4_pct  = round(q4_rev / tot_rev * 100, 1)
print(f"\n    Q4 share of total revenue: {q4_pct}%")
print(f"    {'>> Q4 spike detected — promotional discount effect' if q4_pct > 27 else 'Revenue evenly distributed across quarters'}")

# ── 4. Category Breakdown ────────────────────────────────────────
print(f"\n[4] REVENUE BY CATEGORY")
cat_rev = (
    df.groupby("category")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
cat_rev["share_%"] = (cat_rev["revenue"] / cat_rev["revenue"].sum() * 100).round(1)
cat_rev["revenue_lakh"] = (cat_rev["revenue"] / 1e5).round(2)
print(cat_rev[["category", "revenue_lakh", "share_%"]].to_string(index=False))

# Top 5 products
print(f"\n    TOP 5 PRODUCTS BY REVENUE")
top5 = (
    df.groupby("product")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
    .reset_index()
)
top5["revenue_lakh"] = (top5["revenue"] / 1e5).round(2)
print(top5[["product", "revenue_lakh"]].to_string(index=False))

# ── 5. Regional Performance ──────────────────────────────────────
print(f"\n[5] REGIONAL PERFORMANCE")
region_stats = (
    df[df["region"] != "Unknown"]
    .groupby("region")
    .agg(
        total_orders   = ("order_id", "count"),
        total_revenue  = ("revenue", "sum"),
        avg_order_value= ("revenue", "mean"),
    )
    .sort_values("total_revenue", ascending=False)
    .reset_index()
)
region_stats["revenue_lakh"]   = (region_stats["total_revenue"] / 1e5).round(2)
region_stats["avg_order_value"] = region_stats["avg_order_value"].round(0)
print(region_stats[["region", "total_orders", "revenue_lakh", "avg_order_value"]].to_string(index=False))

# ── 6. Discount Impact ───────────────────────────────────────────
print(f"\n[6] DISCOUNT IMPACT ON REVENUE")
df["discount_band"] = pd.cut(
    df["discount"],
    bins=[-0.01, 0.0, 0.10, 0.20, 1.0],
    labels=["No Discount", "1–10%", "11–20%", "21%+"]
)
disc_impact = (
    df.groupby("discount_band", observed=True)
    .agg(
        orders         = ("order_id", "count"),
        avg_qty        = ("quantity", "mean"),
        total_revenue  = ("revenue", "sum"),
    )
    .reset_index()
)
disc_impact["avg_qty"]       = disc_impact["avg_qty"].round(2)
disc_impact["revenue_lakh"]  = (disc_impact["total_revenue"] / 1e5).round(2)
print(disc_impact[["discount_band", "orders", "avg_qty", "revenue_lakh"]].to_string(index=False))

# ── 7. Segment Comparison ────────────────────────────────────────
print(f"\n[7] CUSTOMER SEGMENT ANALYSIS")
seg = (
    df[df["customer_segment"] != "Unknown"]
    .groupby("customer_segment")
    .agg(
        orders    = ("order_id", "count"),
        revenue   = ("revenue", "sum"),
        avg_value = ("revenue", "mean"),
    )
    .sort_values("revenue", ascending=False)
    .reset_index()
)
seg["revenue_lakh"] = (seg["revenue"] / 1e5).round(2)
seg["avg_value"]    = seg["avg_value"].round(0)
print(seg[["customer_segment", "orders", "revenue_lakh", "avg_value"]].to_string(index=False))

# ── 8. Key Insights ──────────────────────────────────────────────
top_cat    = cat_rev.iloc[0]["category"]
top_region = region_stats.iloc[0]["region"]
top_seg    = seg.iloc[0]["customer_segment"]
top_prod   = top5.iloc[0]["product"]

print(f"\n[8] KEY INSIGHTS SUMMARY")
print(f"    • Total revenue analysed : ₹{tot_rev/1e7:.2f} Cr")
print(f"    • Top revenue category   : {top_cat}")
print(f"    • Top selling product    : {top_prod}")
print(f"    • Best performing region : {top_region}")
print(f"    • Dominant segment       : {top_seg}")
print(f"    • Q4 revenue share       : {q4_pct}% (discount-driven spike)")
print(f"    • Orders with discount   : {(df['discount']>0).sum():,} / {len(df):,} ({(df['discount']>0).mean()*100:.1f}%)")

print(f"\n{'='*60}")
print("EDA complete. Clean data saved to data/retail_sales_clean.csv")
print("="*60)
