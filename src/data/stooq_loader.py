from pathlib import Path
import pandas as pd

def load_stooq_daily(csv_path: str | Path) -> pd.DataFrame:
    # load daily OHLCV data from Stooq
    csv_path = Path(csv_path)

    if not csv_path.exists():
        raise FileNotFoundError(f"Missing file: {csv_path}")

    df = pd.read_csv(csv_path)

    # standardize column names
    df.columns = [c.strip().lower() for c in df.columns]

    # keep only the columns we care about
    keep = ["date", "open", "high", "low", "close", "volume"]
    df = df[[c for c in keep if c in df.columns]]

    # basic validation
    missing = set(keep) - set(df.columns)
    if missing:
        raise ValueError(f"CSV missing columns: {sorted(missing)}")

    # clean and sort
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)

    return df