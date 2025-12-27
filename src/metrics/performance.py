import pandas as pd

def cumulative_return(daily_returns: pd.Series) -> float:
    # total return over the whole period
    r = daily_returns.dropna()
    if r.empty:
        return 0.0
    return (1 + r).prod() - 1


def equity_curve(daily_returns: pd.Series, start: float = 1.0) -> pd.Series:
    # portfolio value over time starting at 1
    r = daily_returns.fillna(0.0)
    return start * (1 + r).cumprod()


def max_drawdown(daily_returns: pd.Series) -> float:
    # worst peak-to-trough loss
    curve = equity_curve(daily_returns)
    peak = curve.cummax()
    drawdown = curve / peak - 1
    return drawdown.min()