from pathlib import Path

from data.stooq_loader import load_stooq_daily
from engine.portfolio import make_6040_portfolio
from engine.costs import apply_rebalance_costs
from engine.regimes import REGIMES, slice_regime
from metrics.performance import cumulative_return, max_drawdown, equity_curve
from metrics.plots import save_equity_curve_plot, save_drawdown_plot


def main():
    # load data
    spy = load_stooq_daily(Path("data/raw/SPY.csv"))
    ief = load_stooq_daily(Path("data/raw/IEF.csv"))

    # build 60/40 portfolio (gross)
    df = make_6040_portfolio(spy, ief)

    # apply rebalance costs -> adds ret_6040_net + turnover
    df = apply_rebalance_costs(df, cost_bps_per_1_turnover=10.0)

    # gross stats
    total_gross = cumulative_return(df["ret_6040"])
    mdd_gross = max_drawdown(df["ret_6040"])

    # net stats
    total_net = cumulative_return(df["ret_6040_net"])
    mdd_net = max_drawdown(df["ret_6040_net"])
    avg_turnover = df["turnover"].mean()

    # charts (gross)
    eq_gross = equity_curve(df["ret_6040"])
    dd_gross = eq_gross / eq_gross.cummax() - 1
    save_equity_curve_plot(df["date"], eq_gross, Path("outputs/6040_equity_curve.png"))
    save_drawdown_plot(df["date"], dd_gross, Path("outputs/6040_drawdown.png"))

    # charts (net)
    eq_net = equity_curve(df["ret_6040_net"])
    dd_net = eq_net / eq_net.cummax() - 1
    save_equity_curve_plot(df["date"], eq_net, Path("outputs/6040_net_equity_curve.png"))
    save_drawdown_plot(df["date"], dd_net, Path("outputs/6040_net_drawdown.png"))

    # output (quick sanity check)
    print(df.tail(5)[["date", "ret_spy", "ret_ief", "ret_6040", "ret_6040_net", "turnover"]])

    print("\n60/40 Summary (Gross):")
    print(f"Cumulative return: {total_gross:.2%}")
    print(f"Max drawdown:      {mdd_gross:.2%}")

    print("\n60/40 Summary (Net, 10 bps per 1.0 turnover):")
    print(f"Cumulative return: {total_net:.2%}")
    print(f"Max drawdown:      {mdd_net:.2%}")
    print(f"Avg daily turnover:{avg_turnover:.4f}")

    # regime analysis (net)
    print("\nRegime Analysis (Net Returns):")
    for name, (start, end) in REGIMES.items():
        sub = slice_regime(df, start, end)

        # skip tiny slices
        if len(sub) < 10:
            continue

        reg_ret = cumulative_return(sub["ret_6040_net"])
        reg_mdd = max_drawdown(sub["ret_6040_net"])

        print(f"\n{name}")
        print(f"Period: {start} to {end}")
        print(f"Cumulative return: {reg_ret:.2%}")
        print(f"Max drawdown:      {reg_mdd:.2%}")

    print("\nSaved charts:")
    print("outputs/6040_equity_curve.png")
    print("outputs/6040_drawdown.png")
    print("outputs/6040_net_equity_curve.png")
    print("outputs/6040_net_drawdown.png")


if __name__ == "__main__":
    main()