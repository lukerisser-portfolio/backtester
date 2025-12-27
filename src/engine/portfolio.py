import pandas as pd

def make_6040_portfolio(spy: pd.DataFrame, ief: pd.DataFrame) -> pd.DataFrame:
    # keep date + close only
    spy_df = spy[["date", "close"]].copy()
    ief_df = ief[["date", "close"]].copy()

    # compute daily returns
    spy_df["ret_spy"] = spy_df["close"].pct_change()
    ief_df["ret_ief"] = ief_df["close"].pct_change()

    # align on dates
    df = pd.merge(
        spy_df[["date", "ret_spy"]],
        ief_df[["date", "ret_ief"]],
        on="date",
        how="inner",
    )

    df = df.dropna().reset_index(drop=True)

    # simple daily rebalanced 60/40 portfolio
    df["ret_6040"] = 0.60 * df["ret_spy"] + 0.40 * df["ret_ief"]

    return df