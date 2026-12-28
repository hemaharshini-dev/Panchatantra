"""Run from the project root with python -m experiments.compare."""

from copy import deepcopy
from pathlib import Path
from statistics import fmean
from unittest.mock import patch

from panchatantra.backtest import simulate
from panchatantra.strategy import Decision, decide
from panchatantra.data import load_config, load_prices
from panchatantra.factors import Vote, calculate
from panchatantra.report import export, monthly, summary, write_csv


NAMES = ("baseline", "early_exit", "late_exit", "ten_day_dip", "one_day_rise",
         "long_dip", "breakout", "rising_average")
GATES = {"need_trend": (0,), "need_momentum": (1,), "need_pullback": (2,),
         "need_volatility": (3,), "need_concentration": (4,),
         "quiet_dip": (2, 3), "quiet_uptrend_dip": (0, 2, 3)}


def gated(name):
    def signal(votes, invested, config):
        d = decide(votes, invested, config)
        if d.action == "BUY" and any(not votes[j].passed for j in GATES[name]):
            return Decision("STAY OUT", d.score, f"{name} blocked entry. {d.reason}")
        return d
    return signal


def alternative(name, votes, prices, i):
    changed = list(votes)
    if name == "ten_day_dip":
        changed[1] = Vote("Ten day dip", prices[i], "<", prices[i-10])
    elif name == "one_day_rise":
        changed[1] = Vote("One day rise", prices[i], ">", prices[i-1])
    elif name == "long_dip":
        changed[0] = Vote("Long dip", prices[i], "<", votes[0].threshold)
    elif name == "breakout":
        changed[2] = Vote("Above short mean", prices[i], ">", votes[2].threshold)
    elif name == "rising_average":
        changed[1] = Vote("Rising average", fmean(prices[i-9:i+1]), ">",
                          fmean(prices[i-14:i-4]))
    return tuple(changed)


def compare(root, out):
    config = load_config()
    summaries = []
    for split in ("development", "validation"):
        frame = load_prices(split, root=root, config=config)
        if frame.index.max().year > 2024:
            raise ValueError("Out-of-scope data")
        prices = frame.usd_per_eur.tolist()
        votes = calculate(frame.usd_per_eur, config)
        for name in (*NAMES, *GATES):
            c = deepcopy(config)
            if name in ("early_exit", "late_exit"):
                c["rules"]["exit"] = .6 if name == "early_exit" else .2
            rows = [(date.date(), prices[i], alternative(name, votes[i], prices, i))
                    for i, date in enumerate(frame.index) if frame.is_evaluation.iloc[i]]
            for stress in (False, True):
                # Isolate experimental entry checks inside this single-threaded replay.
                with patch("panchatantra.backtest.decide", gated(name) if name in GATES else decide):
                    run = simulate(rows, c, stress=stress)
                months = list(monthly(run.days, run.wallet.initial, c["risk"]["monthly_target"]))
                s = summary(name, run, months)
                s.update(split=split, double_cost=stress,
                         less_best=s["pnl"] - max(0, s["best"] or 0))
                for year in range(2021, 2025):
                    changes = [m["pnl"] for m in months if m["month"].startswith(str(year))]
                    s[str(year)] = sum(changes) if changes else None
                summaries.append(s)
                folder = out / split / ("double" if stress else "normal")
                folder.mkdir(parents=True, exist_ok=True)
                export(folder / name, run, months)
    write_csv(out / "comparison.csv", summaries)
    return summaries


if __name__ == "__main__":
    from datetime import datetime
    destination = Path("reports/experiments") / datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    print(destination)
    for row in compare(Path("data"), destination):
        print(row["split"], row["variant"], "2x" if row["double_cost"] else "1x",
              *(round(row[k], 2) if row[k] is not None else "-" for k in
                ("pnl", "trades", "less_best", "breaches", "2021", "2022", "2023", "2024")))
