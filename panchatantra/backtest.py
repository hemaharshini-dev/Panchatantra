"""Replay one fixed evaluation window. Signal dates precede execution dates."""

import json
from dataclasses import asdict, dataclass
from pathlib import Path

from .factors import Vote, calculate
from .portfolio import Balance, Order, Wallet
from .risk import Risk, buy_size
from .strategy import Decision, decide


@dataclass(frozen=True)
class Day:
    balance: Balance
    votes: tuple[Vote, ...] | None
    signal: Decision
    queued: Order | None
    reasons: tuple[str, ...]
    peak: float
    drawdown: float
    halted: bool
    stop: float | None


@dataclass
class Replay:
    wallet: Wallet
    days: list[Day]

    def save(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        trades = [dict(asdict(t), pnl=t.pnl, excess_loss=t.excess_loss)
                  for t in self.wallet.trades]
        records = []
        for d in self.days:
            record = asdict(d)
            for vote, fields in zip(d.votes or (), record["votes"] or ()):
                fields["passed"] = vote.passed
            records.append(record)
        payload = {"days": records, "trades": trades}
        path.write_text(json.dumps(payload, default=str, indent=2, allow_nan=False), encoding="utf8")


def replay(frame, config, *, stress=False):
    votes = calculate(frame.usd_per_eur, config)
    observations = [(day.date(), float(price), row)
                    for day, price, row, active in zip(frame.index, frame.usd_per_eur,
                                                       votes, frame.is_evaluation)
                    if active]
    return simulate(observations, config, stress=stress)


def simulate(observations, config, *, stress=False):
    """Consume (date, reference, votes) rows. Only window length is known in advance."""
    if not observations:
        raise ValueError("Empty evaluation window")
    wallet = Wallet(config, stress=stress)
    risk = Risk(wallet.initial)
    limits = config["risk"]
    days = []
    for i, (day, price, votes) in enumerate(observations):
        balance = wallet.observe(day, price)
        reasons = risk.update(wallet, limits)
        signal = decide(votes, wallet.entry is not None, config)
        remaining = len(observations) - i - 1
        if wallet.entry:
            if signal.action == "SELL":
                reasons.append("score exit")
            if remaining == 1:
                reasons.append("scheduled liquidation")
            if reasons:
                wallet.sell(", ".join(reasons) + ". " + signal.reason)
        elif signal.action == "BUY" and not risk.halted:
            if remaining < 2:
                reasons.append("too late to enter")
            else:
                spend, budget = buy_size(balance.equity, balance.cash, wallet.rate, limits)
                if spend > 0:
                    wallet.buy(spend, budget, signal.reason)
                else:
                    reasons.append("zero spend")
        days.append(Day(balance, votes, signal, wallet.pending, tuple(reasons),
                        risk.peak, risk.drawdown, risk.halted, risk.stop))
    if wallet.pending or wallet.entry:
        raise RuntimeError("Unsettled position at window end")
    return Replay(wallet, days)


def development_demo(frame, config):
    result = replay(frame, config)
    path = Path("reports/development/ledger.json")
    result.save(path)
    w = result.wallet
    worst = max(result.days, key=lambda d: d.drawdown)
    halt = next((d.balance.day for d in result.days if d.halted), "none")
    print(f"{len(result.days)} observations | {len(w.trades)} trades | "
          f"{sum(t.pnl > 0 for t in w.trades)} wins")
    print(f"Final USD {w.cash:,.2f} | net {w.cash-w.initial:+.2f} "
          f"({w.cash/w.initial-1:+.2%}) | costs {w.costs:.2f}")
    print(f"Max drawdown {worst.drawdown:.3%} on {worst.balance.day} | halt: {halt}")
    print(f"Losses beyond budget: {sum(t.excess_loss > 1e-8 for t in w.trades)}")
    print(f"Ledger: {path}")
