import yfinance as yf
import pandas as pd
import os

TICKERS = {
    # Friction-First Core
    "V": "Visa",
    "MA": "Mastercard",
    "PYPL": "PayPal",
    "XYZ": "Block",
    "COIN": "Coinbase",
    "PLTR": "Palantir",
    "NOW": "ServiceNow",
    "SNOW": "Snowflake",
    "DDOG": "Datadog",
    "NVDA": "Nvidia",
    "AMZN": "Amazon",
    # Legacy Control Group
    "IBM": "IBM",
    "ORCL": "Oracle",
    "INTC": "Intel",
    "HPQ": "HP",
    # Personal Watchlist
    "BB": "BlackBerry",
    "NOK": "Nokia",
    "ERIC": "Ericsson",
    "MSFT": "Microsoft",
    "GOOGL": "Google",
}

RAW_PATH = "data/raw"
os.makedirs(RAW_PATH, exist_ok=True)

def pull_financials(ticker, name):
    print(f"Pulling {name} ({ticker})...")
    
    stock = yf.Ticker(ticker)
    
    income = stock.quarterly_income_stmt
    
    if income.empty:
        print(f"  WARNING: No data for {ticker}, skipping.")
        return
    
    income = income.T
    income.index.name = "date"
    income.reset_index(inplace=True)
    income["ticker"] = ticker
    income["company"] = name
    
    output_path = f"{RAW_PATH}/{ticker}_quarterly.csv"
    income.to_csv(output_path, index=False)
    print(f"  Saved to {output_path}")
    


def pull_annual(ticker, name):
    print(f"Pulling annual {name} ({ticker})...")

    stock = yf.Ticker(ticker)

    income = stock.income_stmt

    if income.empty:
        print(f"  WARNING: No annual data for {ticker}, skipping.")
        return

    income = income.T
    income.index.name = "date"
    income.reset_index(inplace=True)
    income["ticker"] = ticker
    income["company"] = name

    output_path = f"{RAW_PATH}/{ticker}_annual.csv"
    income.to_csv(output_path, index=False)
    print(f"  Saved to {output_path}")


if __name__ == "__main__":
    for ticker, name in TICKERS.items():
        pull_financials(ticker, name)
    
    print("Quarterly pull complete. Starting annual pull...")
    
    for ticker, name in TICKERS.items():
        pull_annual(ticker, name)
    
    print("All done.")


