import pandas as pd

def apply_rebalance_costs(
    returns_df: pd.DataFrame,
    w_spy: float = 0.60,
    w_ief: float = 0.40,
    cost_bps_per_1_turnover: float = 10.0,
) -> pd.DataFrame:
    # assumes daily rebalance back to target weights
    # turnover ~ how much you trade to get back to target weights

    df = returns_df.copy()

    # start weights at target
    w1 = w_spy
    w2 = w_ief

    turnovers = []
    net_rets = []

    for r1, r2, gross in zip(df["ret_spy"], df["ret_ief"], df["ret_6040"]):
        # weights drift during the day
        w1_drift = w1 * (1 + r1)
        w2_drift = w2 * (1 + r2)
        total = w1_drift + w2_drift

        w1_drift /= total
        w2_drift /= total

        # rebalance back to target -> turnover is how much we trade
        turnover = abs(w_spy - w1_drift) + abs(w_ief - w2_drift)

        # cost in decimal (bps -> percent -> decimal)
        cost = (cost_bps_per_1_turnover / 10000.0) * turnover

        net_ret = gross - cost

        turnovers.append(turnover)
        net_rets.append(net_ret)

        # after rebalance, weights reset
        w1, w2 = w_spy, w_ief

    df["turnover"] = turnovers
    df["ret_6040_net"] = net_rets
    return df