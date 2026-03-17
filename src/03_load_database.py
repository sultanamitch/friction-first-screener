import pandas as pd
import glob
import os
from sqlalchemy import create_engine, text



CLEAN_PATH = "data/clean"
DB_PATH = "database/friction_first.db"

engine = create_engine(f"sqlite:///{DB_PATH}")


COMPANIES = [
    # Friction-First Core
    ("V", "Visa", "friction-first", "Payments"),
    ("MA", "Mastercard", "friction-first", "Payments"),
    ("PYPL", "PayPal", "friction-first", "Payments"),
    ("XYZ", "Block", "friction-first", "Payments"),
    ("COIN", "Coinbase", "friction-first", "Payments"),
    ("PLTR", "Palantir", "friction-first", "Data/Infra"),
    ("NOW", "ServiceNow", "friction-first", "Data/Infra"),
    ("SNOW", "Snowflake", "friction-first", "Data/Infra"),
    ("DDOG", "Datadog", "friction-first", "Data/Infra"),
    ("NVDA", "Nvidia", "friction-first", "Data/Infra"),
    ("AMZN", "Amazon", "friction-first", "Data/Infra"),
    # Legacy Control Group
    ("IBM", "IBM", "legacy", "Legacy Tech"),
    ("ORCL", "Oracle", "legacy", "Legacy Tech"),
    ("INTC", "Intel", "legacy", "Legacy Tech"),
    ("HPQ", "HP", "legacy", "Legacy Tech"),
    # Personal Watchlist
    ("BB", "BlackBerry", "watchlist", "Watchlist"),
    ("NOK", "Nokia", "watchlist", "Watchlist"),
    ("ERIC", "Ericsson", "watchlist", "Watchlist"),
    ("MSFT", "Microsoft", "watchlist", "Watchlist"),
    ("GOOGL", "Google", "watchlist", "Watchlist"),
]


def load_companies():
    print("Loading companies table...")
    df = pd.DataFrame(COMPANIES, columns=["ticker", "name", "group", "sector"])
    df.to_sql("companies", engine, if_exists="replace", index=False)
    print(f"  Loaded {len(df)} companies.")
    
    
def load_financials():
    print("Loading financials table...")
    files = glob.glob(f"{CLEAN_PATH}/*_clean.parquet")
    
    dfs = []
    for filepath in files:
        df = pd.read_parquet(filepath, engine="fastparquet")
        dfs.append(df)
    
    combined = pd.concat(dfs, ignore_index=True)
    combined.to_sql("financials", engine, if_exists="replace", index=False)
    print(f"  Loaded {len(combined)} rows across {len(files)} companies.")
    
    

def load_annual():
    print("Loading financials_annual table...")
    files = glob.glob(f"{CLEAN_PATH}/*_annual.parquet")

    dfs = []
    for filepath in files:
        df = pd.read_parquet(filepath, engine="fastparquet")
        dfs.append(df)

    combined = pd.concat(dfs, ignore_index=True)
    combined.to_sql("financials_annual", engine, if_exists="replace", index=False)
    print(f"  Loaded {len(combined)} rows across {len(files)} companies.")

    
if __name__ == "__main__":
    load_companies()
    load_financials()
    load_annual()
    print("Database ready at:", DB_PATH)
    
    
