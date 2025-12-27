import pandas as pd

REGIMES = {
    "GFC (2008–2009)": ("2007-10-01", "2009-06-30"),
    "COVID Crash (2020)": ("2020-02-01", "2020-04-30"),
    "Inflation Shock (2022)": ("2022-01-01", "2022-12-31"),
}

def slice_regime(df: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    # filter rows between start and end dates
    mask = (df["date"] >= start) & (df["date"] <= end)
    return df.loc[mask].reset_index(drop=True)