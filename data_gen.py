import os
import pandas as pd
import numpy as np
import random

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

# ---------------------------------------------------------
# 1️⃣ BRAND SIZE CHART (for Amazon, Myntra, Flipkart, Meesho, Zara, H&M)
# ---------------------------------------------------------

brands = ["Amazon", "Myntra", "Flipkart", "Meesho", "Zara", "H&M"]
sizes = ["XS", "S", "M", "L", "XL"]

def generate_brand_chart():
    rows = []
    for brand in brands:
        for size in sizes:
            # typical measurement ranges
            base = {
                "XS": (82, 86),
                "S":  (86, 92),
                "M":  (92, 98),
                "L":  (98, 106),
                "XL": (106, 115)
            }

            chest_min, chest_max = base[size]
            waist_min = chest_min - 12
            waist_max = chest_max - 12

            rows.append([
                brand,
                size,
                chest_min,
                chest_max,
                (chest_min + chest_max) / 2,
                waist_min,
                waist_max
            ])

    df = pd.DataFrame(rows, columns=[
        "Brand", "SizeLabel",
        "Chest_min_cm", "Chest_max_cm", "Chest_avg_cm",
        "Waist_min_cm", "Waist_max_cm"
    ])

    df.to_csv("data/brand_size_chart.csv", index=False)
    print("Generated: data/brand_size_chart.csv")

# ---------------------------------------------------------
# 2️⃣ BRAND PRODUCTS (simple product inventory for recommendations)
# ---------------------------------------------------------

categories = ["T-Shirt", "Shirt", "Sweatshirt", "Hoodie", "Jacket", "Kurta"]
colors = ["Black", "White", "Blue", "Red", "Green", "Grey", "Brown"]

def generate_brand_products():
    rows = []
    product_id = 1

    for brand in brands:
        for _ in range(40):  # 40 products per brand
            rows.append([
                product_id,
                brand,
                random.choice(categories),
                random.choice(colors),
                random.choice(sizes),
                random.randint(499, 2999)
            ])
            product_id += 1

    df = pd.DataFrame(rows, columns=[
        "ProductID", "Brand", "Category", "Color", "AvailableSize", "Price"
    ])
    df.to_csv("data/brand_products.csv", index=False)
    print("Generated: data/brand_products.csv")

# ---------------------------------------------------------
# 3️⃣ MEASUREMENTS DATASET (200+ synthetic entries)
# ---------------------------------------------------------

def label_by_measurements(chest):
    if chest < 86: return "XS"
    if chest < 92: return "S"
    if chest < 98: return "M"
    if chest < 106: return "L"
    return "XL"

def generate_measurements(n=250):
    rows = []
    for _ in range(n):
        height = np.random.normal(170, 8)  # avg ~170cm
        chest  = np.random.normal(95, 10)
        waist  = chest - random.randint(10, 16)
        hip    = chest + random.randint(4, 12)

        size_label = label_by_measurements(chest)

        rows.append([
            round(height, 1),
            round(chest, 1),
            round(waist, 1),
            round(hip, 1),
            size_label
        ])

    df = pd.DataFrame(rows, columns=[
        "height_cm", "chest_cm", "waist_cm", "hip_cm", "label"
    ])
    df.to_csv("data/measurements.csv", index=False)
    print(f"Generated: data/measurements.csv ({n} rows)")

# ---------------------------------------------------------
# Run all generators
# ---------------------------------------------------------

if __name__ == "__main__":
    generate_brand_chart()
    generate_brand_products()
    generate_measurements(250)

    print("\nAll sample CSV datasets generated successfully!")
