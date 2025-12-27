# Backtester

## What this project does

I built a small portfolio analytics tool in Python to see how a simple 60/40 portfolio 
(60% equities via SPY, 40% Treasuries via IEF) performs across different market environments.

Instead of trying to “beat the market,” the focus is on:
returns and drawdowns
how rebalancing costs affect long-term results
stress periods like 2008, 2020, and 2022

The primary case study is a daily rebalanced **60/40 portfolio** consisting of equities (SPY) and U.S. Treasuries (IEF).


## Project structure

backtester/
│
├── data/
│ ├── raw/ # Raw CSV price data (SPY, IEF, sample data)
│ └── clean/ # Reserved for cleaned datasets (not used yet)
│
├── outputs/ # Saved charts and visualizations
│
├── src/
│ ├── data/ # Data loading logic
│ ├── engine/ # Portfolio construction, costs, regimes
│ ├── metrics/ # Performance metrics and plots
│ ├── run_demo.py # Single-asset analysis
│ └── run_portfolio.py# 60/40 portfolio analysis
│
├── tests/ # Reserved for future tests
├── README.md
└── .gitignore


## Data

Daily historical OHLCV price data is stored locally as CSV files in `data/raw/`.

Required files:
`SPY.csv` — equities (S&P 500 ETF)
`IEF.csv` — U.S. Treasuries (7–10Y)

Data is sourced from **Stooq** and loaded directly from disk.  
A small `sample_daily.csv` file is included for quick testing and developme

## How to run

### Setup
Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install pandas matplotlib numpy
```


### Data
Daily historical price data is stored locally as CSV files in `data/raw/`.

Required files:
- `SPY.csv` — equities (S&P 500 ETF)
- `IEF.csv` — U.S. Treasuries (7–10Y)

Data is sourced from **Stooq** and loaded directly from disk.


### Run single-asset analysis
Runs a basic return and drawdown analysis on a single asset (defaults to SPY):

```bash
python src/run_demo.py SPY
```

Outputs:
- console summary statistics
- equity curve and drawdown charts saved to `outputs/`


### Run 60/40 portfolio analysis
Builds and evaluates a daily rebalanced 60/40 portfolio (SPY / IEF), including transaction costs and regime analysis:

```bash
python src/run_portfolio.py
```

Outputs:
- gross vs net portfolio performance
- average daily turnover
- performance across major market regimes (2008, 2020, 2022)
- equity and drawdown charts saved to `outputs/`