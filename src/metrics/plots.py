from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

def save_equity_curve_plot(dates: pd.Series, equity: pd.Series, out_path: str | Path):
    # save an equity curve chart
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    plt.figure()
    plt.plot(dates, equity)
    plt.title("Equity Curve")
    plt.xlabel("Date")
    plt.ylabel("Value")
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()

def save_drawdown_plot(dates: pd.Series, drawdown: pd.Series, out_path: str | Path):
    # save a drawdown chart
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    plt.figure()
    plt.plot(dates, drawdown)
    plt.title("Drawdown")
    plt.xlabel("Date")
    plt.ylabel("Drawdown")
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()