import sys
from pathlib import Path

from data.stooq_loader import load_stooq_daily
from metrics.performance import cumulative_return, max_drawdown, equity_curve
from metrics.plots import save_equity_curve_plot, save_drawdown_plot

def main():
    # usage: python src/run_demo.py SPY
    asset = sys.argv[1].upper() if len(sys.argv) > 1 else "SPY"

    data_path = Path(f"data/raw/{asset}.csv")
    df = load_stooq_daily(data_path)

    # returns
    df["daily_return"] = df["close"].pct_change()

    # curves
    eq = equity_curve(df["daily_return"])
    peak = eq.cummax()
    dd = eq / peak - 1

    # stats
    total_ret = cumulative_return(df["daily_return"])
    mdd = max_drawdown(df["daily_return"])

    # save charts
    save_equity_curve_plot(df["date"], eq, Path(f"outputs/{asset}_equity_curve.png"))
    save_drawdown_plot(df["date"], dd, Path(f"outputs/{asset}_drawdown.png"))

    # console output
    print(f"Asset: {asset}")
    print(df.tail(5)[["date", "open", "high", "low", "close", "volume", "daily_return"]])
    print("\nSummary:")
    print(f"Cumulative return: {total_ret:.2%}")
    print(f"Max drawdown:      {mdd:.2%}")
    print(f"\nSaved charts to outputs/{asset}_equity_curve.png and outputs/{asset}_drawdown.png")

if __name__ == "__main__":
    main()
