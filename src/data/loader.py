from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = {"date", "open", "high", "low", "close", "volume"}

def load_daily_ohlcv(csv_path: str | Path) -> pd.DataFrame:
    """
    Load a daily OHLCV CSV with columns:
    date, open, high, low, close, volume
    Returns a cleaned DataFrame sorted by date.
    """
    csv_path = Path(csv_path)

    if not csv_path.exists():
        raise FileNotFoundError(f"Missing file: {csv_path}")

    df = pd.read_csv(csv_path)
    df.columns = [c.lower() for c in df.columns]

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"{csv_path.name} is missing columns: {sorted(missing)}")

    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)

    return df