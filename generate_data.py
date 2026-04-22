"""
generate_data.py
Generates a realistic 50,000-row retail sales dataset with intentional
nulls and duplicates to simulate real-world messy data.
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

CATEGORIES = {
    "Electronics":    ["Laptop", "Smartphone", "Headphones", "Tablet", "Charger"],
    "Clothing":       ["T-Shirt", "Jeans", "Jacket", "Saree", "Kurta"],
    "Groceries":      ["Rice (5kg)", "Cooking Oil", "Sugar", "Wheat Flour", "Pulses"],
    "Home & Kitchen": ["Pressure Cooker", "Mixer Grinder", "Water Bottle", "Bedsheet", "Curtains"],
    "Books":          ["NCERT Physics", "Python Crash Course", "Data Science Handbook", "Novel", "Dictionary"],
}
REGIONS   = ["North", "South", "East", "West", "Central"]
SEGMENTS  = ["Retail", "Wholesale", "Online"]
PRICE_MAP = {
    "Laptop": 45000, "Smartphone": 18000, "Headphones": 2500, "Tablet": 12000, "Charger": 500,
    "T-Shirt": 499, "Jeans": 1299, "Jacket": 1899, "Saree": 2499, "Kurta": 799,
    "Rice (5kg)": 299, "Cooking Oil": 180, "Sugar": 50, "Wheat Flour": 120, "Pulses": 150,
    "Pressure Cooker": 1299, "Mixer Grinder": 2500, "Water Bottle": 299, "Bedsheet": 899, "Curtains": 799,
    "NCERT Physics": 350, "Python Crash Course": 599, "Data Science Handbook": 799, "Novel": 299, "Dictionary": 199,
}

rows = []
start = datetime(2023, 1, 1)

for i in range(50000):
    cat  = random.choice(list(CATEGORIES))
    prod = random.choice(CATEGORIES[cat])
    date = start + timedelta(days=random.randint(0, 729))
    qty  = random.randint(1, 10)
    base = PRICE_MAP[prod]
    disc = round(random.choice([0, 0, 0, 5, 10, 15, 20, 25]) / 100, 2)
    region   = random.choice(REGIONS) if random.random() > 0.02 else None   # 2% nulls
    segment  = random.choice(SEGMENTS) if random.random() > 0.01 else None  # 1% nulls
    rows.append({
        "order_id":         f"ORD-{100000 + i}",
        "date":             date.strftime("%Y-%m-%d"),
        "product":          prod,
        "category":         cat,
        "region":           region,
        "customer_segment": segment,
        "quantity":         qty,
        "unit_price":       base,
        "discount":         disc,
        "revenue":          round(base * qty * (1 - disc), 2),
    })

df = pd.DataFrame(rows)

# Inject 200 duplicate rows to simulate real-world issues
dupes = df.sample(200, random_state=1)
df = pd.concat([df, dupes], ignore_index=True)

output_path = "data/retail_sales_raw.csv"
df.to_csv(output_path, index=False)

print(f"Dataset generated successfully!")
print(f"  Total rows    : {len(df):,}")
print(f"  Total nulls   : {df.isnull().sum().sum()}")
print(f"  Duplicate rows: {df.duplicated().sum()}")
print(f"  Saved to      : {output_path}")
