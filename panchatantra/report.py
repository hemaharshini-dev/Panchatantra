"""Compare strategies with the same wallet, quotes and fill timing within each split."""

import csv
import json
from copy import deepcopy
from datetime import datetime
from itertools import groupby
from math import fsum
from pathlib import Path
from statistics import mean

from .backtest import Day, Replay, simulate
from .factors import calculate
from .portfolio import Wallet
from .strategy import Decision


def passive(rows, config, fraction):
    """One purchase on observation two, liquidation on the last, no risk controls."""
    wallet = Wallet(config)
    days = []
    peak = wallet.initial
    for i, (day, price, _) in enumerate(rows):
        b = wallet.observe(day, price)
        peak = max(peak, b.equity)
        if fraction and i == 0 and len(rows) >= 3:
            # No active stop or risk budget. Exclude benchmark budgets from reporting.
            wallet.buy(wallet.initial * fraction, wallet.initial, "Passive allocation")
        elif i == len(rows) - 2 and wallet.entry:
            wallet.sell("Scheduled liquidation")
        action = wallet.pending.side if wallet.pending else ("HOLD" if b.units else "STAY OUT")
        days.append(Day(b, None, Decision(action, None, "Benchmark"), wallet.pending, (),
                        peak, 1 - b.equity / peak, False, None))
    return Replay(wallet, days)


def omit(rows, name):
    return [(d, p, tuple(v for v in votes if v.name != name)) for d, p, votes in rows]


def variants(frame, config):
    votes = calculate(frame.usd_per_eur, config)
    rows = [(day.date(), float(p), v) for day, p, v, active in
            zip(frame.index, frame.usd_per_eur, votes, frame.is_evaluation) if active]
    if not rows or any(not v for _, _, v in rows):
        raise ValueError("Complete factor history required")
    yield "baseline", simulate(rows, config)
    yield "stress", simulate(rows, config, stress=True)
    for name, fraction in (("cash", 0), ("passive25", .25), ("passive100", 1)):
        yield name, passive(rows, config, fraction)
    relaxed = deepcopy(config)
    relaxed["rules"].update(entry=.75, exit=.5)
    for vote in rows[0][2]:
        reduced = omit(rows, vote.name)
        slug = vote.name.lower().replace(" ", "_")
        yield f"strict_no_{slug}", simulate(reduced, config)
        yield f"relaxed_no_{slug}", simulate(reduced, relaxed)


def monthly(days, initial, target):
    start = initial
    for month, group in groupby(days, lambda d: d.balance.day.isoformat()[:7]):
        end = list(group)[-1].balance.equity
        change = end - start
        rate = change / start
        yield dict(month=month, start=start, end=end, pnl=change, net_return=rate,
                   target=target, gap_pp=(rate - target) * 100, hit=rate >= target - 1e-12)
        start = end


def summary(name, result, months):
    w, days = result.wallet, result.days
    net = w.cash - w.initial
    pnls = [t.pnl for t in w.trades]
    totals = [fsum(pnls), fsum(m["pnl"] for m in months), days[-1].balance.equity - w.initial]
    if w.units or w.pending or any(abs(net - total) > .01 for total in totals):
        raise ValueError(f"Unreconciled balances in {name}")
    wins = [p for p in pnls if p > 0]
    losses = [p for p in pnls if p < 0]
    low = max(range(len(days)), key=lambda i: days[i].drawdown)
    high = max(days[:low+1], key=lambda d: d.balance.equity)
    return dict(variant=name, pnl=net, net_return=net / w.initial, costs=w.costs,
                trades=len(pnls), wins=len(wins), win_rate=len(wins)/len(pnls) if pnls else None,
                best=max(pnls, default=None), worst=min(pnls, default=None),
                avg_win=mean(wins) if wins else None, avg_loss=mean(losses) if losses else None,
                invested_days=sum(d.balance.units > 0 for d in days),
                exposure=mean(d.balance.units*d.balance.reference/d.balance.equity for d in days),
                drawdown=days[low].drawdown, peak=high.balance.day, trough=days[low].balance.day,
                breaches=sum(t.excess_loss > 1e-8 for t in w.trades),
                halt=next((d.balance.day for d in days if d.halted), None),
                hits=sum(m["hit"] for m in months), months=len(months))


def write_csv(path, rows, fields=None):
    with path.open("w", newline="", encoding="utf8") as file:
        writer = csv.DictWriter(file, fieldnames=fields or list(rows[0]))
        writer.writeheader()
        for row in rows:
            writer.writerow({k: "N/A" if v is None else v for k, v in row.items()})


def export(folder, result, months):
    folder.mkdir()
    decisions, equity = [], []
    for d in result.days:
        b, q = d.balance, d.queued
        row = dict(date=b.day, price=b.reference, invested=bool(b.units), score=d.signal.score,
                   signal=d.signal.action, reason=d.signal.reason, flags=", ".join(d.reasons),
                   stop=d.stop, halted=d.halted, queued=q.side if q else None,
                   queued_id=q.trade_id if q else None, filled=b.fill.order.side if b.fill else None,
                   filled_id=b.fill.order.trade_id if b.fill else None)
        for v in d.votes or ():
            key = v.name.lower().replace(" ", "_")
            for field in ("value", "operator", "threshold", "passed"):
                row[f"{key}_{field}"] = getattr(v, field)
        decisions.append(row)
        equity.append(dict(date=b.day, price=b.reference, cash=b.cash, units=b.units,
                           equity=b.equity, peak=d.peak, drawdown=d.drawdown, halted=d.halted))
    fields = ("id buy_signal buy_date buy_reference buy_effective spend units buy_cost "
              "sell_signal sell_date sell_reference sell_effective proceeds sell_cost "
              "pnl budget excess_loss entry_reason exit_reason").split()
    trades = []
    for t in result.wallet.trades:
        a, z = t.entry, t.exit
        active = a.order.reason != "Passive allocation"
        values = (a.order.trade_id, a.order.signal_date, a.day, a.reference, a.effective,
                  a.dollars, a.units, a.cost, z.order.signal_date, z.day, z.reference,
                  z.effective, z.dollars, z.cost, t.pnl, a.order.risk_budget if active else None,
                  t.excess_loss if active else None, a.order.reason, z.order.reason)
        trades.append(dict(zip(fields, values, strict=True)))
    write_csv(folder / "trades.csv", trades, fields)
    write_csv(folder / "decisions.csv", decisions)
    write_csv(folder / "equity.csv", equity)
    write_csv(folder / "monthly.csv", months)


def comparisons(summaries):
    full = summaries[0]
    for s in summaries:
        if "_no_" in s["variant"]:
            mode, factor = s["variant"].split("_no_")
            yield dict(factor=factor, mode=mode, trades=s["trades"],
                       return_effect_pp=100*(full["net_return"] - s["net_return"]),
                       drawdown_effect_pp=100*(s["drawdown"] - full["drawdown"]))


def charts(folder, days, months):
    from matplotlib.figure import Figure
    from matplotlib.ticker import PercentFormatter, StrMethodFormatter
    from matplotlib.dates import DateFormatter, MonthLocator

    dates = [d.balance.day for d in days]
    fig = Figure(figsize=(11, 6), layout="constrained")
    fig.get_layout_engine().set(hspace=.12)
    top, bottom = fig.subplots(2, sharex=True, height_ratios=[2, 1])
    top.plot(dates, [d.balance.equity for d in days], color="#00746a", lw=1.8)
    top.yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    top.set_title("Account value after costs", loc="left", weight="bold")
    bottom.fill_between(dates, [-d.drawdown for d in days], 0, color="#ba4833")
    bottom.set_title("Distance below the running peak", loc="left", weight="bold")
    bottom.yaxis.set_major_formatter(PercentFormatter(1, decimals=1))
    bottom.xaxis.set_major_locator(MonthLocator(bymonth=[1, 7]))
    bottom.xaxis.set_major_formatter(DateFormatter("%b %Y"))
    for ax in (top, bottom):
        ax.grid(axis="y", alpha=.2)
        ax.spines[:].set_visible(False)
        ax.margins(x=0)
    fig.savefig(folder / "equity.png", dpi=140)

    fig = Figure(figsize=(11, 4), layout="constrained")
    ax = fig.subplots()
    values = [m["net_return"] for m in months]
    ax.bar(range(len(months)), values, color=["#00746a" if v >= 0 else "#ba4833" for v in values])
    ax.axhline(0, color="#374151", lw=.8)
    target = months[0]["target"]
    ax.axhline(target, color="#434190", ls="--", label=f"Target {target:.2%}")
    ax.set_xticks(range(0, len(months), 3), [m["month"] for m in months[::3]])
    ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=2))
    ax.set_title("Monthly return after costs", loc="left", weight="bold")
    ax.legend(loc="lower right")
    ax.spines[:].set_visible(False)
    fig.savefig(folder / "monthly.png", dpi=140)


def fmt(value, spec=".2f"):
    return "N/A" if value is None else format(value, spec)


def markdown(summaries, effects, months, result, config, split):
    s = summaries[0]
    w = result.wallet
    lines = [
        f"# EUR/USD · {split.title()} report",
        f"{result.days[0].balance.day} to {result.days[-1].balance.day} · "
        f"{len(result.days)} published quotes · USD · simulated ECB reference fills",
        f"**{s['net_return']:+.3%} cumulative return.** Starting capital {w.initial:,.2f}, "
        f"closing cash {w.cash:,.2f}. Net P&L {s['pnl']:+.2f} includes {w.costs:.2f} in costs.",
        f"EUR held at {s['invested_days']} of {len(result.days)} daily marks. "
        f"{s['wins']} winners in {s['trades']} trades ({fmt(s['win_rate'], '.2%')}). "
        f"Average win {fmt(s['avg_win'])}, average loss {fmt(s['avg_loss'])}. "
        f"Best trade {fmt(s['best'])}, worst {fmt(s['worst'])}.",
        f"Maximum drawdown {s['drawdown']:.3%} from {s['peak']} to {s['trough']}. "
        f"First halt {s['halt'] or 'none'}. Budget breaches {s['breaches']}.",
        "![Daily equity and drawdown](equity.png)",
        "## Losses beyond the planned budget",
        "The next published quote can cross the stop. Excess uses unrounded amounts.",
    ]
    if s["breaches"]:
        lines.extend(["| Trade | Exit fill | Budget | Net P&L | Excess |",
                      "|---|---|---:|---:|---:|"])
    else:
        lines.append("No closed trade exceeded its planned budget.")
    for t in w.trades:
        if t.excess_loss > 1e-8:
            lines.append(f"| {t.entry.order.trade_id} | {t.exit.day} | {t.entry.order.risk_budget:.2f} "
                         f"| {t.pnl:.2f} | {t.excess_loss:.2f} |")
    lines.extend(["## Comparisons",
        f"Stress multiplies the cost per exchange by {config['account']['stress_multiplier']}. "
        "Passive portfolios convert 25% or 100% on observation two and sell on the last date. "
        "They pay both costs and have no active stops. Cash earns no interest. Exposure is the "
        "average daily share held in EUR. Click a variant for its trades.",
        "| Variant | Net USD | Return | Max drawdown | Trades | Exposure | Costs USD |",
        "|---|---:|---:|---:|---:|---:|---:|"])
    for row in summaries:
        name = row["variant"]
        lines.append(f"| [{name}]({name}/trades.csv) | {row['pnl']:+.2f} | {row['net_return']:+.3%} "
                     f"| {row['drawdown']:.3%} | {row['trades']} | {row['exposure']:.2%} | {row['costs']:.2f} |")
    rules = config["rules"]
    lines.extend(["## What changed when one vote was removed?",
        f"Strict keeps the {rules['entry']:.0%} entry and {rules['exit']:.0%} exit cutoffs. "
        "Relaxed buys with 3 of 4 and sells with 2 or fewer. Return effect is full minus reduced return. "
        "Drawdown effect is reduced minus full drawdown. Both use percentage points. Positive favors keeping the factor.",
        "| Factor | Strict trades | Return effect | Drawdown effect | Relaxed trades | Return effect | Drawdown effect | Interpretation |",
        "|---|---:|---:|---:|---:|---:|---:|---|"])
    for a, b in zip(effects[::2], effects[1::2]):
        label = "Mixed or tied"
        if a["return_effect_pp"] * b["return_effect_pp"] < 0:
            label = "Return flips"
        elif min(a["return_effect_pp"], b["return_effect_pp"]) > 0:
            label = "Higher return with factor"
        elif max(a["return_effect_pp"], b["return_effect_pp"]) < 0:
            label = "Lower return with factor"
        cells = [f"{x['trades']} | {x['return_effect_pp']:+.3f} | {x['drawdown_effect_pp']:+.3f}" for x in (a,b)]
        lines.append(f"| {a['factor']} | {cells[0]} | {cells[1]} | {label} |")
    lines.extend(["Removing a vote also changes trade frequency and costs. Small samples and sign reversals "
                  "limit conclusions. This run cannot establish future profitability.",
        "## Monthly scorecard",
        f"Hit the {months[0]['target']:.2%} target in {s['hits']} of {len(months)} months. "
        f"{sum(m['pnl'] > 0 for m in months)} positive, {sum(m['pnl'] < 0 for m in months)} negative "
        f"and {sum(m['pnl'] == 0 for m in months)} unchanged. "
        "Month-end values include unsold euros. Gap is return minus target in percentage points.",
        "![Monthly returns](monthly.png)",
        "| Month | End USD | Net USD | Return | Gap | Hit |",
        "|---|---:|---:|---:|---:|---|"])
    for m in months:
        lines.append(f"| {m['month']} | {m['end']:.2f} | {m['pnl']:+.2f} | {m['net_return']:+.3%} "
                     f"| {m['gap_pp']:+.3f} | {'Yes' if m['hit'] else 'No'} |")
    lines.append("[Daily balances](baseline/equity.csv) · [Signals](baseline/decisions.csv) · "
                 "[Monthly data](baseline/monthly.csv) · [Summary](summary.csv) · [Factor effects](effects.csv)")
    return "\n\n".join(lines).replace("|\n\n|", "|\n|") + "\n"


def generate(frame, config, root=None, *, split="development"):
    if split not in ("development", "validation", "final"):
        raise ValueError("Unsupported report split")
    start, end = config["windows"][split]
    dates = frame.index[frame.is_evaluation]
    if (dates.empty or dates.min().date() < start or dates.max().date() > end
            or frame.index.max().date() > end):
        raise ValueError("Data does not match the report window")
    if root is None:
        root = Path("reports") / split
    folder = root / datetime.now().strftime("run-%Y%m%d-%H%M%S-%f")
    folder.mkdir(parents=True)
    summaries = []
    for name, result in variants(frame, config):
        months = list(monthly(result.days, result.wallet.initial, config["risk"]["monthly_target"]))
        summaries.append(summary(name, result, months))
        export(folder / name, result, months)
        if name == "baseline":
            baseline, baseline_months = result, months
    effects = list(comparisons(summaries))
    write_csv(folder / "summary.csv", summaries)
    write_csv(folder / "effects.csv", effects)
    (folder / "settings.json").write_text(json.dumps(config, default=str, indent=2), encoding="utf8")
    charts(folder, baseline.days, baseline_months)
    report = folder / "report.md"
    report.write_text(markdown(summaries, effects, baseline_months, baseline, config, split), encoding="utf8")
    return report
