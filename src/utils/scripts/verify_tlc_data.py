# data/check_data.py
import pandas as pd
import os

parquet_dir = "data/raw/tlc"
files = sorted([f for f in os.listdir(parquet_dir) if f.endswith(".parquet")])

print(f"{'Fichier':<45} {'Lignes':>10} {'Colonnes':>9} {'Taille':>8}")
print("-" * 76)

for f in files:
    path = os.path.join(parquet_dir, f)
    size_mb = os.path.getsize(path) / 1024 / 1024
    df = pd.read_parquet(path, columns=None)
    print(f"{f:<45} {len(df):>10,} {len(df.columns):>9} {size_mb:>7.1f}Mo")

print("-" * 76)