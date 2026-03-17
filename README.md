# Friction-First: A Tech Sector Earnings Screener

## Thesis
Companies whose core value proposition is removing friction from business processes — payments, data infrastructure, workflow automation — have outperformed legacy tech in revenue growth and profitability over the past 3 years.

## Dashboard
[View Live Tableau Dashboard](https://public.tableau.com/views/Friction-FirstTechSectorEarningsScreener/Dashboard1)

## Company Universe
**Friction-First Core (11):** Visa, Mastercard, PayPal, Block, Coinbase, Palantir, ServiceNow, Snowflake, Datadog, Nvidia, Amazon

**Legacy Control Group (4):** IBM, Oracle, Intel, HP

**Personal Watchlist (5):** BlackBerry, Nokia, Ericsson, Microsoft, Google

## Key Findings
- Friction-first companies grew revenue at a median 18% annually vs near-zero for legacy (2022-2025)
- Friction-first maintains a structural ~15 percentage point gross margin advantage over legacy
- Legacy EPS contracted in 2024 after cost-cutting exhaustion; friction-first EPS surged +92%
- BlackBerry shows cyclical revenue patterns consistent with lumpy OEM licensing cycles

## Data Limitations
- Analysis covers 3 years (2022-2025) — yfinance returns a maximum of 4 annual periods
- Nokia and Ericsson financials are reported in local currency (EUR and SEK respectively) and are excluded from USD-denominated visualizations. They are included in the watchlist analysis for directional trend purposes only
- Legacy group EPS stabilization in 2025 partially reflects Intel government capital injection ($8.9B CHIPS Act investment) rather than organic recovery
- 2026 data excluded — incomplete fiscal year reporting skews group averages

## Tech Stack
| Tool | Purpose |
|---|---|
| Python | Data ingestion, cleaning, analysis |
| yfinance | Yahoo Finance API — quarterly and annual financials |
| pandas | Data transformation and derived metrics |
| SQLite + SQLAlchemy | Local database with star schema |
| Jupyter Notebook | Analysis and visualization |
| matplotlib | Charts and thesis visualizations |
| Tableau Public | Interactive dashboard |
| Git + GitHub | Version control |

## Project Structure
```
friction-first-screener/
├── data/
│   ├── raw/          ← API pull output (quarterly + annual CSVs)
│   └── clean/        ← Processed Parquet files
├── src/
│   ├── 01_pull_data.py       ← yfinance API ingestion
│   ├── 02_clean_data.py      ← Cleaning pipeline + derived metrics
│   └── 03_load_database.py   ← SQLite loader
├── notebooks/
│   └── 02_friction_first_analysis.ipynb
├── database/
│   └── friction_first.db
├── tableau/          ← CSV exports for Tableau
├── README.md
└── requirements.txt
```

## How to Run
```bash
git clone https://github.com/sultanamitch/friction-first-screener
cd friction-first-screener
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/01_pull_data.py
python src/02_clean_data.py
python src/03_load_database.py
# Open notebooks/02_friction_first_analysis.ipynb in VS Code
```