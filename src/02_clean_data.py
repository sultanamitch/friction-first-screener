import pandas as pd
import numpy as np
import os
import glob



RAW_PATH = "data/raw"
CLEAN_PATH = "data/clean"
os.makedirs(CLEAN_PATH, exist_ok=True)

COLUMNS_WANTED = {
    "Total Revenue": "revenue",
    "Gross Profit": "gross_profit",
    "Operating Income": "operating_income",
    "Net Income": "net_income",
    "Basic EPS": "eps",
}

def clean_ticker(filepath):
    ticker = os.path.basename(filepath).replace("_quarterly.csv", "")
    print(f"Cleaning {ticker}...")

    df = pd.read_csv(filepath)

    available = {k: v for k, v in COLUMNS_WANTED.items() if k in df.columns}
    df = df[["date", "ticker", "company"] + list(available.keys())]
    df = df.rename(columns=available)

    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)

    for col in ["revenue", "gross_profit", "operating_income", "net_income", "eps"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    if "gross_profit" in df.columns and "revenue" in df.columns:
        df["gross_margin_pct"] = (df["gross_profit"] / df["revenue"] * 100).round(2)

    output_path = f"{CLEAN_PATH}/{ticker}_clean.parquet"
    df.to_parquet(output_path, engine="fastparquet", index=False)
    print(f"  Saved to {output_path}")
    

if __name__ == "__main__":
    files = glob.glob(f"{RAW_PATH}/*.csv")
    print(f"Found {len(files)} files to clean.")
    
    for filepath in files:
        clean_ticker(filepath)
    
    print("All done.")


