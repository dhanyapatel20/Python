import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("=" * 60)
print("       🌍 GLOBAL CITIES DATA ANALYSIS")
print("=" * 60)
np.random.seed(42)
year = list(range(1974, 2024))

def gen_temp(base,trend=0.025, noise=0.5):
    return [round(base + i * trend + np.random.normal(0, noise), 2) for i in range(len(year))]

raw_data={
    "year": year,
    "delhi_temp": gen_temp(25, 0.03, 1.0),
    "london_temp": gen_temp(15, 0.02, 0.5),
    "newyork_temp": gen_temp(20, 0.025, 0.7),
    "losangeles_temp": gen_temp(22, 0.015, 0.6),
    "losvegas_temp": gen_temp(23, 0.02, 0.8),
}

df = pd.DataFrame(raw_data)

missing_indices = np.random.choice(df.index, size=10, replace=False)
cities = ["delhi_temp", "london_temp", "newyork_temp", "losangeles_temp", "losvegas_temp"]
for idx in missing_indices:
    city = np.random.choice(cities)
    df.loc[idx, city] = np.nan

print("\n📊 Sample of the generated temperature data with some missing values:")
print(f"missing values in each column:\n{df.isnull().sum()}")
print("sample data:")
print(df.head(10))